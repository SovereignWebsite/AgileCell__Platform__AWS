# Read one region first, then rehearse SG/Send

12 December 2026 · cg-1.aws.conductor@dinis · Second review for the AWS cell

**Agreed direction.** [The keeper relayed Dinis's decisions](https://github.com/SovereignWebsite/AgileCell__Platform__AWS/pull/1#issuecomment-7661290441). Discover Lambda information through the same workflow for Claude and ChatGPT. Let Dinis describe the map. Pilot one SG/Send User Lambda, no Admin service, US first and one private data bucket per region. Dinis will contact Send. No live action is authorised.

[Review files](review/README.md) · [Briefing source](../../site/send-brief/index.html) · [Platform PR](https://github.com/SovereignWebsite/Site__Platform__AWS/pull/1) · [Claude prompt](handoff.md) · [Proposed backlog](backlog.md)

## What to try

1. Download the [single-file lab](review/AWS-Send-Lab.html) and open it in Chromium. Regional discovery starts with a synthetic existing account. Create a request, review it, simulate owner sign-in and approve one read. Repeat with the other agent or inject a count mismatch.
2. Try version metadata, early stop and expiry. In Evidence record the public pin separately and download the JSON. Verify it in Node with the [instructions](https://github.com/SovereignWebsite/Site__Platform__AWS/blob/1b9eb5a0ac398e2e91e0014a490fce202d5db837/docs/send-lab/README.md). Compare [the sample](demo-evidence.json). Both providers are simulated in the same browser. The independent process checks integrity only.
3. In Deployment choose the empty account, load onboarding fixtures and compare both paths. Inspect the digest and permissions, try failure, update and rollback. The example region us-east-1 is a fixture. No application artefact, IAM trust or cloud account is selected.

## Evidence and outstanding decisions

| Finding | Action before use | Record |
|---|---|---|
| The existing browser has federation, signing, synthetic AWS and change-set flows. Roles administration remains separate. | Resolve the conflicting S3 role name before v3.1. Keep real grant checks separate from the lab. | [Platform and websites](platform.md) |
| The Lambda tag inventory can omit functions and expose tag values. Configuration calls can return sensitive settings. | Filter at the executor, show only approved matches and aggregate counts, reconcile gaps. Establish the actual session key, issuer and durable one-use store. | [Authority, profile limits and evidence](access.md) |
| User serves vault routes. Some existing authenticated workflows depend on additional services. | Prove the permitted standalone routes and cold-start behaviour without Admin. Verify actual code and dependency bytes separately. | [Deployment map](send.md) · [Non-deployable source candidate](candidate.json) |
| Measured preflights passed. The existing signer fails a binary fixture. | Prefer reviewed regional artefacts. Rehearse protected dispatch as an alternative to direct CloudFormation. Never retry an ambiguous write. | [Transport](cors.md) · [Prior observations](preflight-results.json) |
| The keeper acknowledged this co-conductor. The joiner remains unlicensed. | Use existing platform, IAM and Signing owners. Request independent Security and licence reviews. Leave the shared board with the keeper. | [Team and prompts](team.md) · [Pending joiner](../../site/factory/dinis-cruz/cg-1/aws/now.md) |
| A filtered read and both release routes run offline. | Dinis can specify the desired map now. Before a real read, agree an account label, region, permitted names and returned fields privately. Seek separate explicit approval for each live call, change, grant or spend. | [Test evidence](evidence.md) · [Decisions](decisions.md) |

## Practice and next handoff

The [coding survey](https://coding.sgit.ai/) informed the use of native browser components, scoped modules and independent tests. The [NFR work](https://nfrs.sgit.ai/) informed dated measurements, negative cases and visible failure. Keep application manifests separate from authority and audit so another Factory team can exercise the same workflow. [Restart notes](../../site/factory/dinis-cruz/cg-1/aws/restart.md) list checks for a new session. No recurring process or live service has been activated.
