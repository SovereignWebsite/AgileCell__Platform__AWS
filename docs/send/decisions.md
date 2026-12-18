# Decision record for the pilot

Proposals by cg-1.aws.conductor@dinis, 12 December 2026. These entries record design choices in the proof of concept. They do not change any owner's existing decision or approve cloud operations.

## 01 | Isolate the workload

[Dinis's direction, relayed by the AWS keeper](https://github.com/SovereignWebsite/AgileCell__Platform__AWS/pull/1#issuecomment-7661290441), supersedes the initial London and private Admin proposal. Select one [User Lambda](send.md). Use a US region first with a separate retained data bucket for each account and region. Keep artefacts and customer data isolated. No Admin service and no DNS move. Reconcile the new-account mission with the earlier platform-account decision before naming a live target. The example region remains illustrative.

**Consequence.** Verify application authorisation and persistence across cold starts. Keep affected routes disabled until Send confirms the supported User-only contract. Health and limits alone cannot establish vault correctness. The [manifest](candidate.json) pins source evidence and deliberately leaves deployment blocked.

## 02 | Keep one plan for both executors

Prefer browser-signed regional CloudFormation using versioned, pre-staged artefacts. Keep CI for reproducible build and signing. Where the signed response cannot be read, the control boundary cannot be enforced or an endpoint is unavailable, send a digest-bound job to a protected runner. A change of executor requires new approval. Never fall back after an ambiguous write. [Measurements and counterexamples](cors.md) explain why.

For a real implementation, split the work as follows.

1. Resolve a private account label to the identity and partition under the owner's control. Match the STS account, approved role, current region and owned resources. Capture a stable inventory digest without secrets. A clean installation fails closed on a same-name resource.
2. Resolve one reviewed release record with immutable code, dependency, template, size, configuration and signature references. Compare byte digests, reject untrusted builders and stale manifests. Separate signed release provenance from an operator's decision. Store public definitions separately from private account mappings.
3. Show the local diff, complete role chain, affected storage, exposure and cost implications. Obtain explicit approval **before** any live change-set creation, including bootstrap, staging and IAM prerequisites. Reject unknown resources, replacements, broad grants, macros or changed trust.
4. Inspect every page of the returned change set and template. The approval must cover the full ARN, create/update mode, request ID, before-state hash, release hash, role, parameters, route, expiry and previous healthy version. Reconcile immediately before execution. Require a new decision for drift or timeout. Do not silently broaden a role.
5. Execute once. Correlate stack events, workflow job steps, client tokens, AWS request IDs and immutable manifests. Reconcile lost responses. Stage and test an isolated candidate before a separately controlled alias switch. Require affirmative smoke results. A skipped, missing or inconclusive step cannot produce a pass.
6. Compare observed state independently. Record first install with no recovery point. For later releases require storage and schema compatibility, preserved versions and fresh approval of the reverse plan. A data migration needs its own recovery procedure. Retain buckets and logs.

**Consequences.** No deployment server for A. B adds a trust and availability dependency. Browser dispatch needs a protected origin and authenticated handoff. Pin the workflow and deployment environment. Keep pull-request jobs without cloud credentials. Reject unapproved refs, runtime inputs and generic commands. The existing destructive full-cycle workflow is excluded. Neither executor is live in the lab.

## 03 | One read per grant

Start with an approved name and regional counts. Require a new grant for a published version. The [access design](access.md) keeps Google human identity, session proof, licence checks, resource authority and AWS execution separate. Reuse the broker work and licence checks. Prefer a signed receipt from a trusted runner when the requesting session lacks a proven key or route. Direct delivery remains a separate experiment. No owner tokens, borrowed browser session or credentials in conversation.

**Consequence.** A direct metadata call can reveal excessive information to the caller. Limit the broker's own AWS role and output before returning it. Require durable, atomic one-use authorisation, time bounds, revocation and independent audit. The UI and [proof tests](session-proof.test.cjs) consume each grant once. The lab signs a snapshot with a separate disposable key. Neither mechanism supplies the production trust boundary.

## 04 | Keep integration independent

Dinis authorised topic branches and unsigned draft contributions. Ask the receiving keeper for identity confirmation and independent review of each head. Keep the signed integration path. Leave the AWS policy, existing role trustees and release pipelines unchanged. The [joiner](../../site/factory/dinis-cruz/cg-1/aws/now.md) is a proposed record only.
