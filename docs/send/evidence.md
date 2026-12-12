# Test evidence and limits

12 December 2026 UTC · Development artefacts only · [Platform review](https://github.com/SovereignWebsite/Site__Platform__AWS/commit/53b346423fe3200273b8e8d74975dfbdbea7d5f9) · [Cell base](https://github.com/SovereignWebsite/AgileCell__Platform__AWS/commit/7e80de1f85208906e38ba98d39aac4b761201fe7)

## Observed in this review

| Check | Result | What it does and does not establish |
|---|---|---|
| Lab models | 18 deployment and 8 verifier tests passed | Same definition on both routes. Three regions and two account states. Rejected stale plans, fault injection, no-op, concurrency, changed scope, tampering, denial, expiry and recovery. |
| Chromium UI | 5 journeys passed at the source and the same 5 passed on the single-file export | Explicit owner actions, desktop and mobile, downloadable plans, failed candidate, browser and pipeline modes, monitored expiry and negative cases. Chromium ran offline, with no off-page application requests. |
| Existing platform PoCs and cookie check | 47 PoC tests and 1 cookie check passed | Together with the new lab, 79 tests in one run. Separately, [17 upstream test files](platform.md) passed. Some coverage overlaps. |
| Browser and process isolation, session proof and replay | 10 tests passed | Real in-memory WebCrypto, independent Node recipient, pinned browser sealer, proof of possession, tampering, redaction and single-use enforcement inside a process. No claim of production process isolation or durable replay defence. |
| Earlier work rerun | 6 broker, 14 Lambda Base and 12 SGit API policy tests passed | Offline replay only. See [access](access.md) and [Send](send.md) for repositories, revisions and scope. No live deployment tests run. |
| Source comparison | 10 reviewed files match the v0.34.6 baseline. 12 append handlers there, six in v0.34.0. | [AST and byte checker](verify-send.py) imports no upstream deployment code. The two snapshots have the same dependency-list fingerprint. It cannot identify the deployed code. |
| Transport | [13 AWS and 1 GitHub OPTIONS responses](preflight-results.json) allowed the measured combinations. 14 synthetic positives and 2 negative controls passed in local Chromium. | No AWS or GitHub operation sent by the preflight tool. A local POST was processed even though Chromium could not read its response. Never infer that a failed browser call is safe to repeat. |
| Existing signer and role templates | [Loopback test](verify-platform.cjs) verified a signed request shape, readable 403, blocked preflight, hidden final response, unknown twin call refusal, template hash matches, duplicate role and binary hash mismatch. | No live credentials, deployment, role or S3 upload. The synthetic origin cannot establish an AWS endpoint's actual CORS policy. |
| Local site gates | Platform build, link previews, policy, leak scan, HTML and accessibility passed on 20 pages. | The neutral share card and external link warnings for Google Identity Services and GitHub signup remain. A local check cannot sign a draft commit. |
| AWS cell gate | Build, size, link previews, policy, leak, cookies, HTML and accessibility passed on 8 pages. | The neutral card and GitHub signup warnings remain. The signer step ran before the draft commit and saw zero new commits. The unsigned contribution must be reviewed and integrated under a keeper signature. |

**Example receipt.** [The exported journal](demo-evidence.json) came from the single-file lab in offline Chromium. It records a fresh simulated install, explicit owner review, nine verifier checks and expiry by advancing the lab clock. The release, timeline, identities and all observations are synthetic. It is an unsigned example of a report, unsuitable for attesting a real account.

## Reproduce

Use Node 24.24.0, Playwright 1.62.1 and Chromium 138.0.7204.0 or an equivalent browser. The platform and cell are separate checkouts. Set AWS_PLATFORM_DIR to the absolute platform checkout. Optional CHROMIUM_PATH selects a local browser for the new Node tests and CHROMIUM selects it for Python Playwright. From the platform root:

```sh
node --test test/send-lab/*.test.mjs test/send-lab/ui.test.cjs test/poc-*.test.mjs test/no-cookies.test.mjs
node docs/send-lab/standalone.mjs > AWS-Send-Lab.html
bash tools/check.sh
```

From this cell's docs/send directory:

```sh
node --test session-proof.test.cjs session-isolation.test.cjs
node verify-platform.cjs "$AWS_PLATFORM_DIR"
python3 preflight.py
python3 preflight.py --browser
python3 verify-send.py "$SEND_SOURCE_DIR"
```

The cross-repository sealer test requires the original pinned bytes. SEND_SOURCE_DIR must be the upstream checkout at 522192cdb262551bd495452b4503869ce306690c for a match. Use the older main baseline for the expected mismatch. Only the separately documented [opt-in preflight measurement](cors.md) contacts AWS service roots. Keep it outside offline suites. The site gate checks outbound public links and installs test dependencies.

**Evidence needed next.** Recheck source and candidate digests, key provenance, actual account and role, deployment and change-set IDs, API behaviours on encrypted disposable data, error metrics over an adequate observation window, independent receipt and denial after expiry. A missing or skipped check is unverified. No live Google login, role assumption, Lambda call, function URL, customer data, signed AWS response or current AWS account inventory was used to produce this lab.
