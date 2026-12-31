// Offline, disposable Chromium contexts. All pages are supplied locally by Playwright interception.
// Run with node --test session-isolation.test.cjs using Playwright and its Chromium, or CHROMIUM_PATH.
const {test} = require('node:test')
const assert = require('node:assert/strict')
const {randomUUID, webcrypto: {subtle}} = require('node:crypto')
const {chromium} = require('playwright')

test('browser memory remains context-local while an explicit public proof verifies in Node', async t => {
    const browser = await chromium.launch({headless: true, executablePath: process.env.CHROMIUM_PATH})
    t.after(() => browser.close())
    const origin = 'https://demo.invalid/'
    const openPage = async () => {
        const context = await browser.newContext({serviceWorkers: 'block'})
        await context.route('**/*', route => route.request().url() === origin
            ? route.fulfill({contentType: 'text/html', body: '<title>Offline verifier fixture</title>'})
            : route.abort())
        const page = await context.newPage()
        await page.goto(origin)
        return page
    }
    const [a, b] = await Promise.all([openPage(), openPage()])
    const challenge = randomUUID()
    const proof = await a.evaluate(async value => {
        window.fixtureId = crypto.randomUUID()
        const keys = await crypto.subtle.generateKey({name: 'ECDSA', namedCurve: 'P-256'}, false, ['sign', 'verify'])
        const signature = await crypto.subtle.sign({name: 'ECDSA', hash: 'SHA-256'}, keys.privateKey,
            new TextEncoder().encode(value))
        return {
            publicKey: await crypto.subtle.exportKey('jwk', keys.publicKey),
            signature: Array.from(new Uint8Array(signature)), extractable: keys.privateKey.extractable
        }
    }, challenge)
    assert.equal(proof.extractable, false)
    assert.equal(await a.evaluate(() => typeof window.fixtureId), 'string')
    assert.equal(await b.evaluate(() => typeof window.fixtureId), 'undefined')
    assert.equal(typeof globalThis.fixtureId, 'undefined')
    const verifier = await subtle.importKey('jwk', proof.publicKey, {name: 'ECDSA', namedCurve: 'P-256'}, false, ['verify'])
    const verify = value => subtle.verify({name: 'ECDSA', hash: 'SHA-256'}, verifier,
        Uint8Array.from(proof.signature), Buffer.from(value))
    assert.equal(await verify(challenge), true)
    assert.equal(await verify(randomUUID()), false)
    await a.reload()
    assert.equal(await a.evaluate(() => typeof window.fixtureId), 'undefined')
})

// Set AWS_PLATFORM_DIR to a checkout of Site__Platform__AWS to exercise the real browser sealer.
test('the pinned SGit v2 browser sealer round-trips a fixture to a disposable Node recipient',
    {skip: !process.env.AWS_PLATFORM_DIR && 'set AWS_PLATFORM_DIR for the cross-repository test'}, async t => {
    const {readFileSync} = require('node:fs')
    const {resolve} = require('node:path')
    const {createHash} = require('node:crypto')
    const hash = data => createHash('sha256').update(data).digest('hex')
    const source = readFileSync(resolve(process.env.AWS_PLATFORM_DIR, 'site/poc/lib/envelope.mjs'))
    // Site__Platform__AWS at 2b047f4c7461c013f84c309bf701b54f029d0f92.
    assert.equal(hash(source), '74c3e306c94fef6636aadbf50499ebe5006b368376e266764785a844ecea2b08')

    const browser = await chromium.launch({headless: true, executablePath: process.env.CHROMIUM_PATH})
    t.after(() => browser.close())
    const context = await browser.newContext({serviceWorkers: 'block'})
    const origin = 'https://demo.invalid/'
    await context.route('**/*', route => {
        const url = route.request().url()
        if (url === origin) return route.fulfill({contentType: 'text/html', body: '<title>Offline seal</title>'})
        if (url === origin + 'envelope.mjs') return route.fulfill({contentType: 'text/javascript', body: source})
        return route.abort()
    })
    const page = await context.newPage()
    await page.goto(origin)
    const pair = await subtle.generateKey({name: 'RSA-OAEP', modulusLength: 4096, hash: 'SHA-256',
        publicExponent: Uint8Array.of(1, 0, 1)}, false, ['encrypt', 'decrypt', 'unwrapKey'])
    const publicBytes = Buffer.from(await subtle.exportKey('spki', pair.publicKey))
    const requestSha256 = hash(randomUUID())
    const envelope = await page.evaluate(async input => {
        const {sealForAgent} = await import('/envelope.mjs')
        return sealForAgent({...input, credentials: {sample: 'harmless-test-only', Expiration: '2000-01-01T00:00:00Z'}})
    }, {encryptPem: publicBytes.toString('base64'), toFingerprint: 'sha256:' + hash(publicBytes).slice(0,16),
        requestSha256, assumedRoleArn: 'fixture-only'})
    assert.equal(envelope.schema, 'licence-to-execute/grant/0.1')
    assert.equal(JSON.stringify(envelope).includes('harmless-test-only'), false)
    const decode = data => Buffer.from(data, 'base64')
    const body = JSON.parse(decode(envelope.payload))
    assert.equal(body.v, 2)
    const key = await subtle.unwrapKey('raw', decode(body.w), pair.privateKey,
        {name: 'RSA-OAEP'}, {name: 'AES-GCM'}, false, ['decrypt'])
    const open = async bytes => JSON.parse(Buffer.from(await subtle.decrypt(
        {name: 'AES-GCM', iv: decode(body.i)}, key, bytes)))
    const ciphertext = decode(body.c)
    const plain = await open(ciphertext)
    assert.equal(plain.request_sha256, requestSha256)
    assert.equal(plain.credentials.sample, 'harmless-test-only')
    ciphertext[0] ^= 1
    await assert.rejects(open(ciphertext), {name: 'OperationError'})
})
