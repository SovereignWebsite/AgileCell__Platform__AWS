"""Measure public CORS preflights, never the underlying AWS or GitHub calls.

Run python3 preflight.py --probe. Python 3 and curl are sufficient.
Default invocation runs offline checks. Use --browser for a local Playwright replay.
"""
import concurrent.futures
import json
import subprocess
import sys

ORIGIN = 'https://aws.platform.sovereignweb.site'
REGION = 'eu-west-2'
SIGNED = ('authorization', 'x-amz-date', 'x-amz-security-token')
AS_JSON = SIGNED + ('content-type',)
AWS_JSON = AS_JSON + ('x-amz-target',)
GITHUB = ('authorization', 'content-type', 'x-github-api-version')
FUNCTIONS = f'https://lambda.{REGION}.amazonaws.com/2015-03-31/functions/'
SAMPLE = FUNCTIONS + 'example-only'
CASES = [
    ('STS global', 'POST', 'https://sts.amazonaws.com/', SIGNED),
    ('STS regional', 'POST', f'https://sts.{REGION}.amazonaws.com/', SIGNED),
    ('IAM', 'POST', 'https://iam.amazonaws.com/', SIGNED),
    ('CloudFormation London', 'POST', f'https://cloudformation.{REGION}.amazonaws.com/', SIGNED),
    ('CloudFormation Virginia', 'POST', 'https://cloudformation.us-east-1.amazonaws.com/', SIGNED),
    ('Cloud Control', 'POST', 'https://cloudcontrolapi.us-east-1.amazonaws.com/', AWS_JSON),
    ('Logs', 'POST', f'https://logs.{REGION}.amazonaws.com/', AWS_JSON),
    ('Lambda configuration', 'GET', SAMPLE + '/configuration', SIGNED),
    ('Lambda create', 'POST', FUNCTIONS, AS_JSON),
    ('Lambda update code', 'PUT', SAMPLE + '/code', AS_JSON),
    ('Lambda publish', 'POST', SAMPLE + '/versions', AS_JSON),
    ('Lambda update alias', 'PUT', SAMPLE + '/aliases/example', AS_JSON),
    ('Lambda URL', 'POST', f'https://lambda.{REGION}.amazonaws.com/2021-10-31/functions/example-only/url', AS_JSON),
    ('Actions dispatch', 'POST', 'https://api.github.com/repos/example-owner/example-project/actions/workflows/synthetic.yml/dispatches', GITHUB)
]


def allows(status, fields, method, requested):
    """Fetch, credentials omitted. The actual response must pass CORS separately."""
    methods = {s.strip() for s in fields.get('allow-methods', '').split(',')}
    headers = {s.strip().lower() for s in fields.get('allow-headers', '').split(',')}
    return (200 <= status < 300
            and fields.get('allow-origin') in (ORIGIN, '*')
            and (method in ('GET', 'HEAD', 'POST') or method in methods or '*' in methods)
            and all(h in headers or (h != 'authorization' and '*' in headers) for h in requested))


def probe(case):
    label, method, url, requested = case
    # -q is first to ignore personal curl config. No redirect, arbitrary target,
    # credential, payload or actual operation. The method below is always OPTIONS.
    command = ['curl', '-q', '-sS', '--max-time', '15', '--proto', '=https',
               '--request', 'OPTIONS', '--header', 'Origin: ' + ORIGIN,
               '--header', 'Access-Control-Request-Method: ' + method,
               '--header', 'Access-Control-Request-Headers: ' + ','.join(sorted(requested)),
               '--output', '/dev/null', '--dump-header', '-', '--write-out', '%{http_code}', url]
    result = subprocess.run(command, text=True, capture_output=True)
    if result.returncode:
        return dict(label=label, curl_error=result.returncode)
    status = int(result.stdout[-3:])
    fields = {}
    for line in result.stdout.splitlines():
        if line.startswith('HTTP/'):
            fields = {}
        key, _, value = line.partition(':')
        if key.lower().startswith('access-control-'):
            name = key.lower()[len('access-control-'):]
            fields[name] = ', '.join(x for x in (fields.get(name), value.strip()) if x)
    return dict(label=label, status=status, allowed=allows(status, fields, method, requested), fields=fields)


def check():
    fields = {'allow-origin': '*', 'allow-methods': 'PUT', 'allow-headers': '*'}
    assert not allows(200, fields, 'PUT', SIGNED)
    fields['allow-headers'] = '*, Authorization'
    assert allows(204, fields, 'PUT', SIGNED)
    assert allows(200, fields, 'POST', SIGNED)
    assert not allows(403, fields, 'PUT', SIGNED)
    assert not allows(200, fields, 'PATCH', SIGNED)
    fields['allow-origin'] = 'https://example.invalid'
    assert not allows(200, fields, 'PUT', SIGNED)



def browser():
    """Exercise the measured allow rules offline on two loopback origins."""
    import contextlib
    import http.server
    import os
    import threading
    from playwright.sync_api import sync_playwright

    definitions = [(method, names, 'ok') for _, method, _, names in CASES]
    definitions += [('PUT', AS_JSON, 'missing-auth'), ('POST', SIGNED, 'unreadable')]
    seen = []

    class Local(http.server.BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_OPTIONS(self):
            i = int(self.path[1:])
            method, names, mode = definitions[i]
            seen.append((i, 'OPTIONS'))
            self.send_response(204 if names == GITHUB else 200)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', method)
            self.send_header('Access-Control-Allow-Headers',
                             ','.join(h for h in names if mode != 'missing-auth' or h != 'authorization'))
            self.end_headers()

        def do_GET(self):
            if self.path == '/':
                self.send_response(200)
                self.send_header('Content-Type', 'text/html')
                self.end_headers()
                self.wfile.write(b'<title>Offline CORS controls</title>')
                return
            if not self.path[1:].isdigit():
                self.send_error(404)
                return
            i = int(self.path[1:])
            seen.append((i, self.command))
            self.send_response(200)
            if definitions[i][2] == 'ok':
                self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(b'fixture')

        do_POST = do_GET
        do_PUT = do_GET

    @contextlib.contextmanager
    def local_origin():
        with http.server.ThreadingHTTPServer(('127.0.0.1', 0), Local) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                yield 'http://127.0.0.1:' + str(server.server_port)
            finally:
                server.shutdown()
                thread.join()

    with local_origin() as source, local_origin() as destination, sync_playwright() as pw:
        client = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
        try:
            page = client.new_page()
            page.goto(source)
            for i, (method, names, mode) in enumerate(definitions):
                headers = {name: 'fixture' for name in names}
                if method == 'POST' or method == 'PUT':
                    headers['content-type'] = ('application/json' if 'content-type' in names
                                               else 'application/x-www-form-urlencoded')
                value = page.evaluate("""async ([url, method, headers]) => {
                  try {
                    const r = await fetch(url, {method, headers, credentials:'omit', redirect:'error'})
                    return await r.text()
                  } catch (e) { return e.name }
                }""", [destination + '/' + str(i), method, headers])
                assert value == ('fixture' if mode == 'ok' else 'TypeError'), (i, value)
                assert (i, 'OPTIONS') in seen
                assert ((i, method) in seen) == (mode != 'missing-auth'), (i, seen)
            print('Chromium', client.version, len(CASES), 'allow cases and 2 negative controls passed.')
        finally:
            client.close()


if __name__ == '__main__':
    check()
    if sys.argv[1:] == ['--probe']:
        failures = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
            for result in executor.map(probe, CASES):
                print(json.dumps(result), flush=True)
                failures += int(not result.get('allowed'))
        if failures:
            raise SystemExit(f'{failures} preflight checks failed or did not return a result')
    elif sys.argv[1:] == ['--browser']:
        browser()
    elif sys.argv[1:]:
        raise SystemExit('Usage: python3 preflight.py [--probe | --browser]')
    else:
        print('Preflight policy checks passed offline. Use --probe for public OPTIONS only.')
