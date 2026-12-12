# Temporary AWS access for one licensed session

**12 December 2026 · Decision proposal for the AWS cell · No access issued**

**Start with one read of one published Lambda version through a verifier.** Reuse the existing Licence to Execute (LtE) checks and the one-use broker design. A trusted reader compares the AWS answer against the approved manifest and returns selected facts. The agent never needs the raw function configuration, code, bucket inventory or an AWS credential. Retain the direct STS experiment as a separate Claude workstream with its original limits.

## What already exists

The [AWS conductor's brief][brief] assigns the prototypes to cl-2.aws.dev under IAM and security review. The [IAM brief][iam] describes two flows. Flow A binds a Google sign-in to a statement digest. Flow B exchanges an owner's sign-in for restricted AWS role credentials and encrypts those credentials to a session's published key. The cell repository was seeded later. The working history lives in [the developer record][dev], [the conductor record][con] and [the browser code][page]. Historical results below are the team's reports unless labelled as rerun.

| Stage | Evidence | Boundary |
|---|---|---|
| PoCs 0 to 2 | [Request format][request], [statement verification][flow], [browser checks][checks]. The developer records real Google sign-in and a verified nonce. | The nonce binds a statement in the application. IAM does not evaluate the task in that statement. |
| PoCs 3 to 5 | [Grant page][page] adds strict key binding, commit provenance, account resolution and owner verification. [Container opener][open] checks identity and scope references. The developer reports real Google sign-in with simulated STS, sealing and opening in Claude on 8 December. | No evidence here of an agent using live AWS credentials. The automated example is only an illustration. |
| PoC 6 | The [bootstrap template][template] defines a separate S3 list role. The two records above report that Dinis applied both changes. The [QR and lane review][lane] and [first run review][review] cover delivery. The developer reports a successful harmless write, list and fetch on an SG/Send append lane. | The reviewed first call was `s3:ListAllMyBuckets` for 900 seconds. The recorded real run awaited further input. Bucket inventory is account-wide. It cannot verify one Lambda. |
| PoC 7 | [Single-grant revocation design][revoke] and [security conditions][revReview]. | Design only. No measured cut-off or tested live revocation found. |
| Broker | I reran the earlier [Python spike][broker] against moto. All six tests passed, including replay against a second instance and audit tampering. The [handler][handler] checks signatures, proof of key possession and a one-use conditional write before assuming a role. | Moto does not prove live IAM evaluation. The spike passes through AWS responses and supports operations outside the verifier. Reuse its grant checks with a new restricted adapter. |

**Resolve a conflict before a real Claude run.** The [issued cl-2.aws.dev generation 1 licence][licence] restricts new credentials on its shared environment until Maestro and Dinis narrow that environment. The PoC 6 review covers the proposed calls. It does not change the licence. Have the issuer and Maestro confirm the current generation, ledger, environment and effective conditions. A historical approval for a different session, task or proxy cannot grant authority to this session.

### What the browser actually checks

- The [request builder][request] emits `licence-to-execute/request/0.1`, a random 128-bit identifier, a 15-minute request window, a 900-second AWS session and a role session name ending in eight hex characters from the identifier. The request uses an account label. It assigns `Resource: "*"` for the current list actions.
- The [base checks][checks] cover the request hash and time, pinned licence and key locations, agent and session, live ledger state, the role and actions, and duration. The [page][page] replaces the C6 placeholder with [commit-chain checks][chain], enforces C5k, resolves the label from the owner's saved accounts, verifies the signed Google token and checks the approved subject. A distinct Grant action follows sign-in.
- The current ledger URL targets cl-2 and the key sources are restricted. C7 requires the presence of Resource, without enforcing a per-operation resource match or region. Its real list contains only the S3 list role. Lambda listing is confined to the twin. Generalising this check requires an issuer registry, a strict resource compiler and dedicated tests before adding any profile.
- The [sealer][seal] uses SGit v2 hybrid encryption. [Lane intake][drain] filters envelopes by request hash and recipient fingerprint. The child process gets an allowlisted environment. On the real path the opener also checks STS [GetCallerIdentity][caller] against the expected account, role and session. A matching identity alone cannot prove what session policy was applied. A process with an environment variable can copy it, and clearing references does not establish erasure.

## What this execution environment demonstrated

| Environment | Observed | Still unproven |
|---|---|---|
| This ChatGPT worker | Initial unauthenticated probes of STS and Lambda timed out at six seconds. On retry, unsigned HEAD requests to regional service roots in eu-west-2 returned STS 302, Lambda 403, CloudFormation 404, Logs 404 and S3 405. IAM's global endpoint returned 302. These are HTTP responses through the worker's network path. | Authenticated operations, CORS, upload viability, future egress and the trustworthiness of a credential path. No AWS or SGit CLI was found on PATH. |
| Disposable local Chromium | A random in-memory marker in one browser context was absent in a second context and in the Node process, then disappeared on reload. A signed challenge verified across processes when explicitly passed. The pinned platform sealer encrypted a harmless expired fixture which Node could open. Modified ciphertext failed. | Access to an owner's browser, a secure private key store for this session, hardware isolation, Google sign-in and SGit CLI interoperability here. A process controlling the browser can deliberately bridge contexts. |
| Claude as recorded | The developer records the twin, the SGit environment and the append transport. The [review][review] describes TLS inspection and restrictions for one proposed run. | A fresh run in the current Claude environment, a protected key and process boundary, an actual AWS read and observed expiry. No Claude session was operated for this report. |

**Reproduction.** Run from the directory containing the two test files with Node, Playwright and a disposable Chromium. Set `AWS_PLATFORM_DIR` to a local checkout of Site__Platform__AWS at `2b047f4c7461c013f84c309bf701b54f029d0f92`. Supply `CHROMIUM_PATH` when using a system binary.

```sh
node --test session-proof.test.cjs session-isolation.test.cjs
(cd "$AWS_PLATFORM_DIR" && node --test test/poc-*.test.mjs)
```

Here Node 24.24.0, Playwright 1.62.1 and Chromium 138.0.7204.0 passed **10/10** new tests and **47/47** existing platform PoC tests. The cross-repository case skips if the checkout variable is absent. I also reran the separate [broker suite][brokerTests] using Python 3.12, boto3 and botocore 1.44.18, moto 5.2.6 and cryptography 50.0.1. Reproduce with `python -m unittest -v test_spike` in its spike directory in an isolated, empty environment. The run here blocked outbound socket connections and used moto fixtures. All **6/6** passed. The tests include a separate synthetic issuer and session, a second session, changed request and issuer, wider operation, expiry boundary, revocation, concurrent replay and output projection. The browser sealer's file hash is checked before use. The cryptographic tests are independent of the browser rehearsal, whose `send-lab/request/0.1` records cannot be redeemed.

## Proposed authority chain

1. **Identify the session.** JML records the joiner and responsible parent. ABP and the licence issuer check scope and environment. Resolve a trusted issuer and live ledger by registered account, never from a URL supplied by the requester. Validate agent, session, generation, current licence, key commit and supersession. Require proof of possession of the registered signing key or a short-lived delegated public key bound by that signer. A typed name or session URL is insufficient. Recheck on approval and every redemption. Reject unavailable, stale or halted status.
2. **Freeze the request.** Keep the existing pinned references, status checks and expiry semantics. Introduce a separately versioned broker schema. Require a unique request ID, agent, session, generation, key binding, licence, purpose, task or brief, target account label, region, immutable release digest, exact resources, profile version, operations, requested TTL, intended verifier, creation and expiry. Sign the exact payload bytes with a domain separator, use a strict schema, reject duplicate or extra fields, and verify its SHA-256 digest. Keep the private account mapping outside Git.
3. **Resolve before approval.** A trusted registry resolves the account label, deployment manifest, approved host, resource identifiers and role. Bind the digest of that mapping to the decision. Show the owner the masked account, region, version, time limit, commands, returned fields, excluded data, IAM permissions of the executor and any permissions that cannot be scoped to a resource. A changed policy, release, mapping, owner or target invalidates the decision. If the effective scope cannot be bounded, refuse.
4. **Authenticate the owner.** Use [Google OIDC][google] and [verify the ID token][verifyGoogle] against current signing keys, expected issuer, audience, authorised party when present, exact subject, validity and a fresh challenge bound to the pending request. OAuth access to Google APIs is unnecessary. Require a deliberate approval or rejection after sign-in. For the broker, use a dedicated audience which no AWS role trusts, a protected approval origin, anti-framing headers and server-side verification. Never forward the owner's token to the agent. Record the decision digest and verified approver reference.
5. **Authorise an operation.** The issuer signs a non-bearer grant containing the request and mapping digests, grant ID, approved profile and output fields, session key digest, audience, start and hard expiry, and one permitted use. A separate executor verifies the signature, fresh session proof over the exact command and a single-use server challenge. Atomically check expiry, current status, halt and consumption in a durable store before dispatch. One approval covers one fixed read sequence. General SDK calls, scripts, arbitrary endpoints and caller-supplied IAM documents are excluded.
6. **Run with a dedicated role.** A trusted existing job or minimal authenticated service assumes only its configured target role with [AssumeRole][assume]. Constrain the trust to that executor and apply a generated session policy. The executor alone receives AWS credentials. Enforce a deadline at each step, refuse redirects and validate responses before releasing a fixed set of safe fields. If an operation times out after dispatch, mark it indeterminate and reconcile by request ID. Never silently repeat a write.
7. **Verify independently.** Compare observed metadata with the approved immutable manifest, independently of the deployer's success message. Record per-check status, source and time. Return a signed, filtered receipt. An agent without a demonstrated key binding or reachable authenticated adapter can inspect an exported, signed report offline. Label that mode as review of evidence, with no direct session authority.

A production issuer and executor need separate trust roots. The in-process demonstration uses one test runner, ephemeral keys and synchronous state, without a persistent ledger or a production identity provider.

## Permission profiles for review

All roles below are proposals. **Enable only the metadata reader in the first approved trial.** The next reader can assemble pre-approved observations. Add active endpoint probes and write capabilities as separate decisions. The following table describes the maximum AWS permissions at the trusted execution boundary. The agent receives only the filtered results.

| Profile | Allowed AWS operations and exact target | Result and exclusions |
|---|---|---|
| Lambda metadata reader | `lambda:GetFunctionConfiguration` on the expected published function version, optionally `lambda:GetAlias` for the one release alias. Verify qualified ARN semantics for each operation before rollout. | Return version, runtime, code digest comparison and status only. Drop environment, role, tags, descriptions, network details and raw errors. No account listing or code link. |
| Deployment verifier | Metadata profile plus `cloudformation:DescribeStackResource` for fixed logical IDs in one approved stack, optionally `lambda:GetFunctionUrlConfig` for its alias. For stack-wide status use a separately filtered `cloudformation:DescribeStacks` on the named stack only. | Compare alias routing, stack status, expected bindings and URL authentication. A configured storage binding does not establish successful writes. Consume signed probe and error summaries or mark them unverified. |
| Restricted CloudWatch Logs reader | `logs:FilterLogEvents` on one approved log group. Fix window, filter, page and byte limits at the broker. Prefer a precomputed error count. | Return counts and reviewed categories only. No messages, free-text queries, unmasking or customer identifiers. Any raw logging access remains sensitive. |
| Specific S3 resource reader | Prefer `s3:GetBucketLocation` on one known bucket. For a separately approved test artifact only, permit `s3:GetObjectVersion` on the exact object and approved version. | Return region or a comparison with a known fixture digest. No vault objects, bucket enumeration, arbitrary prefixes, object body or KMS decrypt grant. [HeadObject][head] requires a read permission which can expose data. |
| Lambda configuration planner | No AWS write. Compare the approved manifest with a filtered metadata snapshot. Reuse the metadata role only for a fresh snapshot. | Return a deterministic diff and missing dependencies. Creating a change set is a separate action. |
| Development Lambda deployer, disabled | Reviewed pipeline only. For an existing named development function, propose `lambda:UpdateFunctionCode` and `lambda:PublishVersion` plus the necessary metadata check. Require immutable approved bytes and revision preconditions. | Updating code can exercise the execution role. Exclude arbitrary uploads, IAM administration, production aliases and configuration changes. Fresh provisioning needs a different reviewed plan, including restricted [PassRole][pass] if required. |
| Rollback operator, disabled | `lambda:GetAlias` and `lambda:UpdateAlias` for one fixed alias and approved previous version. Enforce the old revision and complete routing weights in the executor. | Compare again before moving traffic. Verify routing and health after rollback. This cannot reverse a data migration or wider stack change. |

**Reasons to filter before delivery.** [Lambda authorisation][lambdaIAM] gives no function resource type for ListFunctions. [Its schema][lambdaList] and [GetFunctionConfiguration][lambdaCfg] include an environment field. [GetFunction][lambdaGet] also returns a code download URL. Treat those as potentially sensitive even when an example looks harmless. Check [qualified resources][qualified], [alias revisions][alias], [stack resource permissions][stackIAM] and [log group permissions][logsIAM] against the actual release.

**Verification semantics.** Compare the published ZIP's SHA-256 bytes against AWS CodeSha256 after normalising encodings. Differentiate an image digest, a layer digest and a ZIP digest. Test only the pinned SG/Send routes, initially the health and append-limits reads. If the URL uses AWS_IAM, [both invocation permissions][url] belong to an independently approved probe runner. IAM invocation is wider than a single HTTP path. Apply method, path, payload, timeout and response checks in the runner. Keep an append, list and fetch integration sequence on a disposable test vault under separate explicit approval. Never read an existing vault to prove health.

**Operational evidence.** Require a time window, relevant invocation count, [Errors and Throttles][metrics], endpoint response checks and an explicit unknown state for late or absent data. A handled HTTP error can leave the Lambda Errors count unchanged. For [GetMetricStatistics][metricIAM] there is no function-level IAM resource. Prefer a signed, precomputed per-release summary. Otherwise isolate that broader permission behind fixed dimensions and a bounded period, disclose it before approval and exclude it from the base reader.

## Federation and direct delivery

- [AssumeRoleWithWebIdentity][web] exchanges an OIDC token for a role session. The current template pins Google's client and subject. Validate [Google's claim mapping][condition] for the actual token. With `azp` present, IAM's `accounts.google.com:aud` maps to the authorised party and `accounts.google.com:oaud` to the token audience. Without it, both map to the audience. Separately pin the intended subject and reject unrelated clients. Do not repurpose a signature-only token for federation.
- The current read role's maximum is one hour. The application requests 900 seconds, the minimum for these STS role operations. A 15-minute request validity and a 15-minute credential lifetime have different start times. Use the returned AWS expiration, deny late approvals, show both deadlines and forbid automatic renewal. Shorter broker authorisation is possible because the agent receives no AWS token. Role chaining is limited to one hour.
- Review the role, session policy, [permissions boundary][boundary], organisation controls, resource policies and explicit denies. Role and session permissions intersect for identity-based grants. A direct same-account resource grant to a session ARN can bypass implicit limits. Check for such grants before offering a bounded profile. Boundaries never grant rights themselves. Fail closed on oversized policies, including the 2,048-character plaintext limit and packed size constraints. Resolve the account internally, combine resource ARNs with [RequestedRegion][region], pin S3 ownership separately and check cross-region effects.
- Prefer a role session name with a non-personal, collision-resistant grant suffix. Keep the full identifier in the protected audit ledger. The current eight-character suffix is only a correlation hint. With an executor, constrain [session tag keys][tags] and [source identity][source] in trust policies and grant `sts:TagSession` and `sts:SetSourceIdentity` only if required. The ordinary Google flow cannot be assumed to provide arbitrary AWS-specific identity claims. No session label alone proves possession.
- For a future direct experiment retain the existing signed-key and licence checks. Seal to the verified session encryption key, bind the approved request digest inside the ciphertext and use a signed issuer receipt. Treat QR and lane delivery as untrusted transport. The QR carries the request reference and append capability, while the pinned record supplies the public key. Keep the enumeration material solely with the recipient. [SGit PKI][sgit] supplies hybrid encryption. [Vault messaging][messaging] distinguishes append support from the proposed automatic key-to-lane mapping. Do not use chat, Git, clipboard logs or shared environment variables for credentials.
- Direct STS credentials are transferable bearer material once opened. Encryption protects delivery, without enforcing one use or restricting the process after decryption. Require an isolated, approved worker with protected key custody, a fixed task, trusted network path, restricted output and independently verified identity before allowing this route. Otherwise stay with the verifier.

## Expiry, interruption and accountability

For a broker grant, reject every new operation and any pending step after revocation, expiry, key retirement, generation change or a ledger halt. An already dispatched action may complete. Reconcile and report it. Rejection and timeout must leave a visible non-success state.

For issued AWS credentials, a browser stop button, local cleanup or halted licence cannot invalidate a copied token. [AWS role-session revocation][awsRevoke] uses an IAM deny affecting older sessions for that role and takes time to propagate. The narrower [PoC 7 proposal][revoke] targets [aws:userid][userid]. Keep its separate audience, pre-tested permission boundary and fixed deny-only policy. Serialise updates, read back and compare to protect concurrent revocations. Require privileged approval, validate in a twin, then measure propagation with a separately authorised trial. Never grant this power to a verifier.

Record the approved request hash, policy and release hashes, opaque agent and session references, masked target, timestamps, operation, AWS request IDs, selected observations, decision, expiry and signed result digest. Keep the full mapping restricted. Correlate the STS event and service records with CloudTrail. [Data events][trail] such as [Lambda invocation][invoke] and object access require explicit coverage and can add cost. Do not assume completeness or turn them on without approval. Never publish credentials, identity tokens, raw service bodies, bucket names or account numbers.

**Exit test for a live pilot.** The exact target, release, role, IAM scope, runtime environment, spend and call sequence are separately approved. The issuer confirms current standing and session binding. Two sessions try to redeem one harmless approved read. Only the intended one receives the filtered comparison. A changed target, second use, halt and post-expiry attempt all fail. An independent reviewer reconciles the masked receipt with the audit record and notes any missing evidence. This trial has not run.

[brief]: https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/63bf70a5a7965cc992605822a0260fd6809216ec/site/factory/dinis-cruz/cl-2/aws/briefs/cl-2.aws.dev.md
[con]: https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/63bf70a5a7965cc992605822a0260fd6809216ec/site/factory/dinis-cruz/cl-2/aws/now.md
[iam]: https://github.com/SovereignWebsite/Site__Agent__AWS/blob/4edd739b4bcf950e63930cc691e273c4f8b2349f/site/factory/dinis-cruz/cl-2/iam/briefs/2026-12-07__licence-to-execute.md
[dev]: https://github.com/SovereignWebsite/Site__Agent__AWS/blob/4edd739b4bcf950e63930cc691e273c4f8b2349f/site/factory/dinis-cruz/cl-2/dev/now.md
[request]: https://github.com/SovereignWebsite/Site__Agent__AWS/blob/4edd739b4bcf950e63930cc691e273c4f8b2349f/site/factory/dinis-cruz/cl-2/dev/poc/3-grant/request.mjs
[flow]: https://github.com/SovereignWebsite/Site__Agent__AWS/blob/4edd739b4bcf950e63930cc691e273c4f8b2349f/site/factory/dinis-cruz/cl-2/dev/poc/2-flow-a/README.md
[open]: https://github.com/SovereignWebsite/Site__Agent__AWS/blob/4edd739b4bcf950e63930cc691e273c4f8b2349f/site/factory/dinis-cruz/cl-2/dev/poc/4-envelope/decrypt.mjs
[drain]: https://github.com/SovereignWebsite/Site__Agent__AWS/blob/4edd739b4bcf950e63930cc691e273c4f8b2349f/site/factory/dinis-cruz/cl-2/dev/poc/6-real/lane-drain.mjs
[broker]: https://github.com/SovereignWebsite/Site__Agent__AWS/blob/4edd739b4bcf950e63930cc691e273c4f8b2349f/site/factory/dinis-cruz/account-b/broker/spike/README.md
[brokerTests]: https://github.com/SovereignWebsite/Site__Agent__AWS/blob/4edd739b4bcf950e63930cc691e273c4f8b2349f/site/factory/dinis-cruz/account-b/broker/spike/test_spike.py
[handler]: https://github.com/SovereignWebsite/Site__Agent__AWS/blob/4edd739b4bcf950e63930cc691e273c4f8b2349f/site/factory/dinis-cruz/account-b/broker/spike/broker.py
[page]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/poc/grant/grant.js
[checks]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/poc/lib/request-checks.mjs
[chain]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/poc/lib/c6.mjs
[seal]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/poc/lib/envelope.mjs
[template]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/cloudformation/bootstrap.yaml
[revoke]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/docs/licence-to-execute/2026-12-08__revoke-one-grant.md
[lane]: https://github.com/SovereignWebsite/Site__Agent__Security/blob/ad20b05fb17a13f77dca95721dca49eec5ec568a/site/factory/dinis-cruz/cl-2/security/licence/cl-2.aws.dev/poc/6-qr-lane.json
[review]: https://github.com/SovereignWebsite/Site__Agent__Security/blob/ad20b05fb17a13f77dca95721dca49eec5ec568a/site/factory/dinis-cruz/cl-2/security/licence/cl-2.aws.dev/poc/6-real-first-run.json
[revReview]: https://github.com/SovereignWebsite/Site__Agent__Security/blob/ad20b05fb17a13f77dca95721dca49eec5ec568a/site/factory/dinis-cruz/cl-2/security/licence/cl-2.aws.dev/poc/7-revoke-design.json
[licence]: https://github.com/SovereignWebsite/Site__Agent__Licence-to-Operate/blob/46b874c10ad5968d7a9f35f0a4c8385a1b281882/site/factory/dinis-cruz/cl-2/licence-to-operate/licences/cl-2.aws.dev/gen1/licence.json
[caller]: https://docs.aws.amazon.com/STS/latest/APIReference/API_GetCallerIdentity.html
[assume]: https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html
[web]: https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html
[condition]: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html
[boundary]: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html
[region]: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-requestedregion
[tags]: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html
[source]: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html
[awsRevoke]: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html
[userid]: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_variables.html
[pass]: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html
[trail]: https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html
[invoke]: https://docs.aws.amazon.com/lambda/latest/dg/logging-using-cloudtrail.html
[head]: https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadObject.html
[lambdaIAM]: https://docs.aws.amazon.com/service-authorization/latest/reference/list_awslambda.html
[lambdaList]: https://docs.aws.amazon.com/lambda/latest/api/API_ListFunctions.html
[lambdaCfg]: https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionConfiguration.html
[lambdaGet]: https://docs.aws.amazon.com/lambda/latest/api/API_GetFunction.html
[qualified]: https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.html
[alias]: https://docs.aws.amazon.com/lambda/latest/api/API_UpdateAlias.html
[stackIAM]: https://docs.aws.amazon.com/service-authorization/latest/reference/list_awscloudformation.html
[logsIAM]: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazoncloudwatchlogs.html
[metricIAM]: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazoncloudwatch.html
[url]: https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html
[metrics]: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html
[google]: https://developers.google.com/identity/openid-connect/openid-connect
[verifyGoogle]: https://developers.google.com/identity/gsi/web/guides/verify-google-id-token
[sgit]: https://pypi.org/project/sgit-ai/0.27.0/
[messaging]: https://sgit.ai/docs/vault-messaging.md
