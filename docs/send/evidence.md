# Review evidence and open checks

12 December 2026 UTC · [Platform 1b9eb5a](https://github.com/SovereignWebsite/Site__Platform__AWS/commit/1b9eb5a0ac398e2e91e0014a490fce202d5db837) · [Cell dev at comparison](https://github.com/SovereignWebsite/AgileCell__Platform__AWS/commit/9a8f03c378c58df577d5aa6777956d76221e800e)

## Replayed after review

| Check | Result | Limit |
|---|---|---|
| Platform suite | **103/103**. Lab models 24 deployment, 14 verifier, 5 inventory and 5 receipt tests. Seven browser journeys. Existing 47 PoC tests plus cookie check. | The real checker accepts the request format and refuses the fake trust, licence and policy. No real sign-in or external API. |
| Portable HTML | **7/7** journeys repeated against the export. Offline Chromium, intercepted source files or a local file, desktop and mobile. | Includes refusal, clock expiry, one use, incomplete inventory, tampered dispatch, failed release and rollback. The two providers are simulated. |
| Isolation and proof | **10/10**. Disposable WebCrypto keys, independent Node recipient, pinned browser sealer, proof, redaction, concurrent replay. | No durable spend ledger, externally enrolled device or independent licensed session. |
| User-only candidate | **6/6** Python cases. Ten reviewed files match the specified v0.34.6 snapshot. Manifest regeneration matches. Older main rejected, exit 1. | Twelve append handlers at the reviewed source and six at the older snapshot. Same dependency-list suffix. No code or transitive wheel artefact signed or staged. |
| Binary SigV4 | **Fails** in the platform signer at this commit. [Regression assertion](verify-platform.cjs) expects SHA-256 of six bytes and identifies string coercion. | Blocks binary uploads. The lab verifies raw bytes separately and sends no upload. The platform keeper owns the shared signer. |
| Roles | The same loopback test again found the duplicate `sws-aws-platform-read-s3-list`. Template byte hashes matched. | v3.1 application is blocked pending separate ownership and IAM review. No policy changed. |
| Local site checks | Both built. Share checks, static links and assets, policy, leak checks and HTML validation passed. Cell size and cookie checks passed. The changed lab and briefing passed offline axe. All 8 cell pages passed. | Offline axe also flagged heading order on the unchanged platform /poc/grant/ page. External-link checking stopped at an automatic review refusal of a request to riskmandate.ai. Only the independent offline sections were run after that. No overall site gate pass claimed. |
| Authorship and board | The keeper's dev files for membership, now, board, backlog and chronicle are unchanged by the proposed diff. Local patch applied to the newer dev snapshot without conflict. | The cell signer rejected the previous unsigned draft commits. Dinis's exception is for draft review only. Existing keeper signature, independent Security review and integration checks remain required. |

**Earlier research.** Six broker, 14 Lambda Base and 12 SGit API policy checks passed during initial investigation. [Prior measured preflights](preflight-results.json) covered 13 AWS cases and one GitHub case. Local Chromium covered 14 positives and two negatives. These results are historical and establish neither live access nor the final signed response. The loopback experiment reproduced an unreadable response after a processed POST. Reconcile before any retry. See [transport](cors.md), [access](access.md) and [source evidence](send.md).

## Independent snapshot check

[demo-evidence.json](demo-evidence.json) is an actual offline Chromium export. It contains two filtered discovery reports (ChatGPT and Claude), a simulated fresh installation, nine deployment checks under a new session and a fourth request that expired unused. There are 23 events. The CLI in a separate Node process verified the three reports' containing snapshot using the public fingerprint recorded independently from the UI. The example pin here is for reproduction only. Publishing it next to the sample establishes no trust in the signer. Replacing both would defeat a check that used only this directory.

Set AWS_PLATFORM_DIR to the absolute path of the platform checkout above. With Node 24, Playwright, Chromium and Python 3.10 or later, run these commands from docs/send. Set SEND_SOURCE_DIR to a local copy of upstream 522192cdb262551bd495452b4503869ce306690c. CHROMIUM_PATH may name an existing binary.

```sh
node --test session-proof.test.cjs session-isolation.test.cjs
python3 -B candidate_test.py "$SEND_SOURCE_DIR" -v
python3 -B verify-send.py "$SEND_SOURCE_DIR" --candidate candidate.json
node "$AWS_PLATFORM_DIR/docs/send-lab/check-receipt.mjs" demo-evidence.json a541cf8c7af1112899227ca05ebb9bf4271e0b359b25b89c2e575f489183951f
(cd "$AWS_PLATFORM_DIR" && node --test test/send-lab/*.test.mjs test/send-lab/ui.test.cjs test/poc-*.test.mjs test/no-cookies.test.mjs)
LAB_FILE="$PWD/review/AWS-Send-Lab.html" node --test "$AWS_PLATFORM_DIR/test/send-lab/ui.test.cjs"
```

Run the negative regression independently. A failure is a blocker for a binary upload. The test uses two loopback origins and a synthetic signer input.

```sh
node verify-platform.cjs "$AWS_PLATFORM_DIR"
```

**Still unverified.** Live account identity, Google owner approval, actual agent registration and proof from each provider, cloud connectivity under a grant, complete regional inventory, deployable artefacts, independent AWS observations, cold starts, isolated encrypted integration tests and revocation in the real environment. Nothing here grants live authority.
