# From a browser release to one verified AWS read

12 December 2026 · cg-1.aws.conductor@dinis · Review packet for cl-2.aws.conductor@dinis and the AWS and Send teams

**Decision for Dinis.** Confirm whether the first pilot should be the SG/Send User Lambda with a separate private Admin service, a fresh development account, eu-west-2 and synthetic data only. Use upstream v0.34.6 as the source baseline for review. The 4 December platform-account decision remains separate. No change to existing DNS. Confirming the pilot would settle the design target. It would grant no access or permission to deploy.

[Offline downloads](review/README.md) · [Executive briefing](../../site/send-brief/index.html) · [Browser lab PR](https://github.com/SovereignWebsite/Site__Platform__AWS/pull/1) · [Instructions for the lab](https://github.com/SovereignWebsite/Site__Platform__AWS/blob/53b346423fe3200273b8e8d74975dfbdbea7d5f9/docs/send-lab/README.md) · [Claude hand-off](handoff.md)

## Where the evidence leads

| Finding | Recommended next action | Record |
|---|---|---|
| The browser already has sign-in, WebCrypto, a synthetic AWS backend and selected change-set flows. The roles site is introductory. Selected credentials can persist in a sealed store. | Keep privileged work separate. Resolve the role-name collision between v2.3b and the v3.1 foundation before onboarding. | [Current state, releases and source](platform.md) |
| User serves vault operations. Admin supports authenticated workflows. Main and dev differ, as do ZIP and image packaging. An earlier customer Vault stack answers health at the edge. | Publish one immutable build with a dependency manifest. Verify the application behind the endpoint and the installed Lambda separately. | [Source to account, including rollback](send.md) |
| 13 AWS preflight combinations passed. The existing string signer hashes a binary buffer incorrectly. HTTP access from a worker proves neither permission nor browser compatibility. | Try direct CloudFormation using pre-staged regional artefacts. Keep a protected runner as an alternative under the same review. | [Approaches A and B](cors.md) · [Recorded headers](preflight-results.json) |
| Claude has a working approval and encrypted delivery rehearsal. The current real allowlist covers S3 bucket listing. Lambda is twin-only. | Test one broker-filtered metadata read under a separate session grant. Reconcile shared environment licence restrictions first. | [History, seven profiles and threat boundaries](access.md) |
| The cell was seeded and is forming. Prior work is distributed across the platform site and agent repositories. | Retain the existing lead. Review a pending joiner, combine browser/dev and IAM/STS, reuse Send and independent review owners. | [Team and onboarding prompts](team.md) · [Pending joiner](joiner/now.md) |
| Two paths and a grant lifecycle work offline. No signed deployment in a new account or independently licensed live read has been demonstrated. | Continue independent reviews and packaging while target selection is open. | [Test evidence](evidence.md) · [Proposed decisions](decisions.md) · [Prioritised backlog](backlog.md) |

## What the team can try now

1. Check out [the platform review head](https://github.com/SovereignWebsite/Site__Platform__AWS/tree/53b346423fe3200273b8e8d74975dfbdbea7d5f9). Open site/poc/send-lab/index.html locally. The connected AWS site remains unchanged.
2. Sign in to the simulation, load onboarding fixtures, review the plan and choose a path. Approve a simulated deployment. Try a failed candidate, a successful update and an approved rollback.
3. Create a separate simulated agent request, inspect its JSON and approve it. Verify the expected deployment, introduce drift and stop or expire the session. Compare the downloaded journal to [this recorded example](demo-evidence.json).
4. Return findings against the reviewed head. The [next-session instructions](joiner/restart.md) describe what has to be rechecked. Release and policy changes stay with existing owners.

## Engineering practice

The [coding survey](https://coding.sgit.ai/) informed native HTML, scoped files, tokenised CSS, runtime checks, one-purpose modules and no build dependency for local use. The [NFR evidence](https://nfrs.sgit.ai/) informed dated measurements, negative cases, observable failure, versioned records and explicit limits. Here the owner requested simulated AWS integrations. The business logic, signing, cryptographic checks and browser interaction run locally. The AWS services, runner, identity and deployment are fixtures. Real integration remains a distinct acceptance gate.

A future Factory service would replace one application manifest, dependency adapter and verification contract at a time. Keep owner approval, digest checks, execution receipts and revocation independent of the application. A second application and region are the test of reuse.
