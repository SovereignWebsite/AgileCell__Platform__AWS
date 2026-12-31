// Run with Node and Playwright against a local Site__Platform__AWS checkout.
// No AWS endpoint, Google session, real credentials or persistent browser profile.
const { chromium } = require("playwright")
const { createServer } = require("node:http")
const { readFileSync } = require("node:fs")
const { resolve } = require("node:path")
const { createHash } = require("node:crypto")
const assert = require("node:assert/strict")

function start(handler) {
  const server = createServer(handler)
  return new Promise((done, reject) => {
    server.once("error", reject)
    server.listen(0, "127.0.0.1", () => {
      done({ server, origin: "http://127.0.0.1:" + server.address().port })
    })
  })
}
function close(server) {
  if (server) server.close()
}

async function main() {
  const root = process.argv[2] || process.cwd()
  const scripts = ["sigv4", "plan", "roles-data", "roles", "transport"].map(
    name => readFileSync(resolve(root, "site", name + ".js"), "utf8"))
  const source = file => readFileSync(resolve(root, "site", file), "utf8")
  const digest = value => createHash("sha256").update(value).digest("hex")
  const bootstrapRoles = [...source("cloudformation/bootstrap.yaml").matchAll(/^ +RoleName: ([a-z0-9-]+)$/gm)].map(m => m[1])
  const foundation = JSON.parse(source("apply/foundation.json")).Resources
  const duplicates = Object.values(foundation).filter(v => v.Type === "AWS::IAM::Role" &&
    bootstrapRoles.includes(v.Properties.RoleName)).map(v => v.Properties.RoleName)
  const hashesMatch = ["foundation", "platform"].every(name =>
    source("apply/index.html").includes(digest(source("apply/" + name + ".json"))))
  assert.ok(bootstrapRoles.length && hashesMatch)
  let app, api, browser
  const seen = []
  try {
    app = await start((request, response) => {
      response.writeHead(200, {
        "Content-Type": "text/html",
        "Content-Security-Policy": "default-src 'none'; script-src 'unsafe-inline'; connect-src " + api.origin
      })
      response.end("<!doctype html><title>Local origin</title>")
    })
    api = await start((request, response) => {
      const path = request.url
      const method = request.method
      const requested = request.headers["access-control-request-headers"] || ""
      seen.push({ method, path, requested })
      const headers = { "Access-Control-Allow-Origin": app.origin }
      if (method === "OPTIONS") {
        headers["Access-Control-Allow-Methods"] = "GET, HEAD, POST"
        headers["Access-Control-Allow-Headers"] = "authorization, content-type, x-amz-date, x-amz-security-token, x-amz-content-sha256"
        response.writeHead(204, headers)
        response.end()
        return
      }
      request.resume()
      // A write can reach the API even if the browser cannot read the response.
      if (path === "/opaque") delete headers["Access-Control-Allow-Origin"]
      response.writeHead(path === "/denied" ? 403 : 200, headers)
      response.end("{}")
    })
    const executablePath = process.env.CHROMIUM_PATH
    browser = await chromium.launch({ executablePath })
    const page = await browser.newPage()
    await page.goto(app.origin + "/?twin")
    for (const content of scripts) await page.addScriptTag({ content })
    const results = await page.evaluate(async origin => {
      const mock = { accessKeyId: "FAKE", secretAccessKey: "SYNTHETIC", sessionToken: "EXAMPLE" }
      const sign = (req, service) => SigV4.sign(req, mock, "eu-west-2", service)
      async function send(method, path, service) {
        const url = origin + path
        const body = method === "GET" ? undefined : "{}"
        const headers = await sign({ method, url, headers: { "content-type": "application/json" }, body }, service)
        try {
          return (await fetch(url, { method, headers, body })).status
        } catch (error) {
          return error.name
        }
      }
      const body = Uint8Array.of(80, 75, 3, 4, 255, 0)
      const hash = (await sign({ method: "PUT", url: origin + "/zip", body }, "s3"))["x-amz-content-sha256"]
      return {
        read: await send("GET", "/read", "lambda"),
        denied: await send("GET", "/denied", "lambda"),
        blocked: await send("PUT", "/blocked", "s3"),
        opaque: await send("POST", "/opaque", "lambda"),
        twinFallback: (await AwsTransport.fetch(origin + "/unknown")).status,
        cors: Plans.corsPlan({}, location.origin).after.CorsRules[0].AllowedMethods,
        usable: ["lambda-deploy", "lambda-invoke", "s3-publish", "roles-admin"].filter(id => Roles.usable(id)),
        hash
      }
    }, api.origin)
    const body = Uint8Array.of(80, 75, 3, 4, 255, 0)
    const { hash, ...summary } = results
    const calls = seen.map(item => item.method + " " + item.path)
    assert.equal(results.read, 200)
    assert.equal(results.denied, 403)
    assert.equal(results.blocked, "TypeError")
    assert.equal(results.opaque, "TypeError")
    assert.equal(results.twinFallback, 501)
    assert.ok(seen.some(item => item.path === "/read" && item.method === "OPTIONS" &&
      ["authorization", "x-amz-security-token", "x-amz-date"].every(name => item.requested.includes(name))))
    assert.ok(calls.includes("OPTIONS /blocked") && !calls.includes("PUT /blocked"))
    assert.ok(calls.includes("POST /opaque") && !calls.some(call => call.endsWith("/unknown")))
    console.log(JSON.stringify({
      chromium: browser.version(), ...summary, calls, hashesMatch, duplicates,
      hashesRawBytes: hash === digest(body), hashesStringCoercion: hash === digest(String(body))
    }, null, 2))
    assert.equal(hash, digest(body), "SigV4 must hash the exact binary body. Block binary uploads until this passes.")
  } finally {
    try { if (browser) await browser.close() } finally { close(app?.server); close(api?.server) }
  }
}
main().catch(error => { console.error(error.message); process.exitCode = 1 })
