# AWS browser platform | Evidence from 12 December 2026

**Use the existing twin and planning components. Keep SG/Send changes in simulation while the team resolves two concrete issues.** The published bootstrap and proposed foundation both declare the same S3 role with different powers. The current signer hashes text, so it cannot sign a raw ZIP upload correctly. A versioned release object in the target region avoids the browser upload step.

**Review update.** The [keeper](https://github.com/SovereignWebsite/AgileCell__Platform__AWS/pull/1#issuecomment-7660958006) confirmed both observations. IAM has proposed a [separate discovery role](https://github.com/SovereignWebsite/Site__Agent__AWS/blob/0279023279e10b857da79d9d264b231c854abb42/site/factory/dinis-cruz/cl-2/iam/design/2026-12-12__lambda-inventory-and-first-deploy.md). Keep v3.1 blocked pending ownership and subject checks. The [later signing prototype](https://github.com/SovereignWebsite/Site__Platform__AWS/commit/0269e2bbc3865c368d5ffe1bea11d82b29d8a020) adds text-signature and canonical JSON work. It has a separate purpose from the live grant verifier. The site observations below remain pinned to the surveyed publication. A newer branch does not establish a newer deployment.

## What was actually observed

| Question | Observation and evidence | Limit |
|---|---|---|
| What is deployed? | Public Chrome displayed [AWS Platform](https://aws.platform.sovereignweb.site/) v0.1.210, 2b047f4, [build 48774783693](https://github.com/SovereignWebsite/Site__Platform__AWS/actions/runs/48774783693). The [roles origin](https://roles.aws.platform.sovereignweb.site/) displayed v0.1.6, 4b1c958, [build 48940912905](https://github.com/SovereignWebsite/Site__Platform__AWS__Roles/actions/runs/48940912905). Both version markers match the respective [console dev][root] and [roles dev][admin] heads. | A version marker does not attest to every deployed byte or any AWS account state. |
| Can a user try it? | The Google button rendered. I chose the synthetic twin, then opened [Lambda](https://aws.platform.sovereignweb.site/?twin), selected the default eu-west-2 and pressed Read functions. It showed three functions and one Firehose stream. The demo-handler details showed Python 3.12, 256 MB, a 30 second timeout, ZIP and x86_64. Recent runs reported no runs in its log group. | No Google login, signed AWS request, grant or change. The displayed absence of runs is insufficient to establish operational health. |
| Is privileged administration ready? | The separate origin showed an introductory page with navigation. Its [home source][adminhome] contains no admin application. The main site's [Roles page logic][access] renders a catalogue. Its optional access map filters navigation. AWS decides authorisation. | The separate origin exists. I found no usable privileged console there. [IAM’s separate hosting proposal][hosting] calls for admin-only publishing before real use. |

Both repositories default to `dev`. The [console main][main] and [roles main][adminmain] heads were initial commits, respectively 326 and eight commits behind dev. A GitHub search across both returned no PRs at intake. Existing work uses many `work/*` and `land/*` branches. A push to dev triggers [console Pages][pages] or [roles Pages][adminpages], checks and versioning. Keep changes on review branches. Merging risks publication.

The [console instructions][rules], [roles instructions][adminrules] and [console ABP][abp] require signed and attributed contributions. Neither repository returned a root AGENTS.md. The ABP names aws.a as keeper from 30 November, despite the earlier keeper in the README. It lists the historical AWS team and their paths. It does not list cg-1. Check the [actual signer implementation][signers], including any repository pin, and confirm the authorised integration path with the keeper. An available GitHub write permission or a branch does not establish a licence.

## How dev differs from the README

| Area | Source evidence | Design consequence |
|---|---|---|
| Google sign-in and federation | [app.js][app] uses Google Identity Services and sends the ID token to STS AssumeRoleWithWebIdentity. It selects a role per operation, passes a duration, session name and optional policy. The [role mapper][roles] can fall back to the legacy read/change pair on access denial. | Pin the expected account, role and edition for a grant or deployment. Do not inherit fallback to a broader role. |
| Local storage | The [README][readme] describes memory-only credentials. The [session code][storeuse] seals the ID token and eligible look roles in [IndexedDB][store] using non-extractable ECDH P-256 and AES-GCM. Account identifiers can be kept for ten years. Plan, change and sensitive tab credentials stay in memory. Look sessions can last an hour, other role classes request 900 seconds. Restored sign-in has extra restrictions. | Sealing protects data at rest. A script running on the origin can use authorised operations. Sign-out drops local records. Forget device also removes the device key. Neither cancels issued STS credentials. |
| Account bootstrap | [Setup][setup] targets the CloudFormation console in us-east-1. [config.js][config] has an empty templateUrl, so the applicable path downloads the prefilled template for owner upload. [v2.3b][bootstrap] trusts a Google client and account subject. The legacy read role includes broad S3 reads alongside AWS managed policies. The change role includes DNS and bucket CORS actions plus guarded platform stack updates. | A clean account still requires an authorised owner to establish trust. The platform stack region is distinct from the application region. Existing read/change roles are unsuitable for agent verification. |
| Plans | [plan.js][plan] provides pure diffs, CORS patches, hashes and change-set refusal. [app.js][changes] implements selected IAM and platform stack operations, including change-set polling. The [8 December record][pins] reports the owner applied v2.3a then v2.3b and the two temporary exceptions were removed. | Reuse the review and polling patterns. The record concerns one platform stack. It provides no evidence of permission to deploy another stack. |
| AWS transport | [SigV4][sig] signs with WebCrypto. [transport.js][transport] sends AWS requests to the synthetic backend when the twin is active and fails closed with a synthetic 501 for unsupported calls. The grant page also has a distinct real STS path. | Keep the new demonstration isolated from real sign-in, grant code and unrestricted fetch. Use injected send functions. |
| Inspection | [S3][s3] uses Cloud Control for bucket inventory and direct S3 for contents. [Lambda][lambda] implements ListFunctions and GetFunctionConfiguration. The [console][lambdaView] combines Firehose reads with [CloudWatch Logs][logs] group and event reads and parses START, END and REPORT records. | [ListFunctions](https://docs.aws.amazon.com/lambda/latest/api/API_ListFunctions.html) and [GetFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionConfiguration.html) can return environment variables. Dropping fields in the browser leaves the AWS caller able to receive them. Use a trusted allowlist projection for agent metadata. Keep raw log lines and bucket contents outside the verifier. |
| Deployment permissions | The [catalogue][later] marks s3-publish, lambda-deploy and lambda-invoke as later. The role mapper refused those and roles-admin in the local probe. | No evidence that the current everyday console can deploy SG/Send. |

### Do not install the two sets of templates in sequence

The [v3.1 guide][guide] describes migration from **v2.2**. Its two published SHA-256 values match both local template files. The foundation defines 17 everyday roles plus RolesAdmin and CfnRoles. The second stack adds the everyday policies. The [IAM page][iam] still describes v3.1 as awaiting application. Treat these files as proposals until account inventory confirms the installed edition.

The newer [v2.3b PlatformReadS3List][agentrole] and [v3.1 ReadS3List][foundation] both declare `sws-aws-platform-read-s3-list`. The former grants s3:ListAllMyBuckets alone. The [v3.1 policy][broad] adds bucket settings, object listing and Cloud Control inventory. [AWS requires role names to be unique within an account](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-role.html). The guide starts by creating the new foundation while the old stack still exists. This conflicts with the newer role name. The finding comes from comparing templates, without attempting migration.

**Proposed acceptance gate.** Identify the stack that owns each named role, reserve a separate agent role, agree migration and rollback with IAM and security, and test both an empty inventory and a v2.3b inventory. Require a negative test for bucket contents and settings. Keep the grant allowlist tied to the reviewed, minimal role. Do not remove or repurpose a live role to resolve the collision.

## Existing SG/Send work to reuse

1. The [23 November plan][vaultPlan] assigns the stack, permissions, twin and user experience. The [V1 to V13 board][board] records decisions for that earlier customer Vault project. Its options do not approve an SG/Send deployment.
2. [VaultDeploy][vaultApi] validates a versioned S3 template index, creates CloudFormation console links for one-stack or access-stack flows and checks an endpoint with time and size bounds. I found no reference to this module from the main console. The [0.5.3 draft][draft] expects a digest-pinned ECR image, a bucket, a secret, an execution role, a public Function URL and CloudFront. Its [edge health response][edge] never reaches the Lambda. Reuse the template validation and events. Verify actual application health, a synthetic authorised operation and the deployed code digest separately.
3. The [customer-account twin][customer] simulates resource waves, rollback, retention and teardown against earlier draft semantics. Passing its tests cannot establish agreement with either the later draft or today's SG/Send release.
4. [send.aws.a's inventory request][snapshot] defines a deployment snapshot, redaction rules and sealed delivery. [The 3 December follow-up][coord] names send.aws.a, dev.2.aws.a and security.aws.a. Use only the minimum required projection for a single Lambda and start fresh storage empty. The [SG/Send pack spec][pack] describes invented data. The [pack definition on work/send.aws.a][fixture] was absent from dev. Do not treat the example as production evidence.
5. [cl-8.aws.lambda's request][lambdaWork] proposes a bounded stack role, a CloudFormation execution role and a function boundary, plus twin tests. Align with this work and Lambda Base before adding a new deployer. Its hello-world scope omits the URL and application storage needed here.

## Existing grant path

[Flow A][flowa] separates a signing client from the platform OAuth client. [Flow B][flowb] checks a commit-pinned request, the licence and ledger, the licensed key and its publication chain. It resolves a real account label against the owner's existing account list, checks the QR lane against the committed request and verifies the nonce-bound Google ID token before a separate approval. Its real path calls STS with the requested policy and seals the credentials to the agent using the [SGit-compatible envelope][envelope]. The optional SG/Send append lane carries encrypted material. Never put the envelope, lane capability or tokens in a report or PR.

The [request checker][checker] pins the cl-2 ledger and Site__Agent__AWS key source. Its 0.1 real allowlist permits only S3 bucket enumeration for 900 seconds. Lambda listing is twin-only. [C7][c7] checks allowed actions and presence of Resource. It does not implement an exact regional Lambda resource validator. Before admitting a new operation, bind an enrolled session key, owner, task, full request ID, account, region, exact ARN and operation to the approved request and recheck expiry, revocation and single use at execution. [Individual early denial][revoke] is a design. A local stop button cannot invalidate STS credentials already delivered.

## Direct browser feasibility

The [console flags and probes][probes] enable CloudFormation, IAM, Cost Explorer and Budgets by default. Lambda, Logs, Firehose, CloudTrail, CloudFront and Route 53 begin unchecked. The probe invokes one read per service and caches the result by service. Its catch path can count a non-network failure before a service response as success. The [Lambda team's prior CORS assessment][corsNote] used SDK metadata. Neither establishes success for a particular write.

| Decision | Test or constraint | Recommendation |
|---|---|---|
| Send a signed request | Cross-origin Authorization requests trigger [browser preflight](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS). A readable 403 confirms response visibility only. A blocked response may follow a completed write. | Record origin, endpoint, region, method, headers, preflight, visible status and operation evidence separately. Reconcile uncertain writes by resource ID, version and digest before retry. |
| Upload the ZIP | [The existing bucket rule][corsPlan] permits GET and HEAD. [S3 CORS](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManageCorsUsing.html) must cover the chosen origin, method and headers. The signer passes the body through TextEncoder. A six-byte fixture produced the hash of the coerced text. | Prefer a signed release manifest naming a versioned object in the [same region](https://docs.aws.amazon.com/lambda/latest/api/API_FunctionCode.html). For direct PUT, first test byte-native hashing, checksum verification and a dedicated artefact prefix. Keep vault data separate. |
| Choose the artefact channel | [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) specify 50 MB zipped through the API and 250 MB unzipped including layers and custom runtimes. | Budget for base64 and browser memory overhead. Enforce expanded size even when using S3. |
| Execute | The main [page CSP][index] permits specific AWS and Google connections. GitHub Actions dispatch and a Function URL use different origins. CORS support alone cannot authorise either. | Evaluate browser-signed CloudFormation change sets first. For blocked operations use a controlled runner bound to the same immutable manifest, target and approval. Do not embed a GitHub credential in the page. |

## Reproduction and results

I compared 46 input files byte for byte against the pinned platform checkout. All **17 selected upstream test files** exited successfully on Node 24.24.0 using synthetic data. These are individual files, not the full platform suite.

```bash
# From Site__Platform__AWS at 2b047f4c7461c013f84c309bf701b54f029d0f92
set -e
for file in sigv4 plan roles/roles poc-allowlist poc-explorer api/redact \
            twin/lambda-firehose twin/logs twin/cloudwatch twin/v3-roles \
            api/cfn-api api/logs-api api/lambda-firehose-api api/vault-deploy \
            twin/vault-deploy twin/vault-teardown api/cfn-deploy-progress
do
  node --permission --allow-fs-read="$PWD" "test/$file.test.mjs"
done
```

Reported checks include 46 for the Lambda and Firehose APIs, 97 for VaultDeploy, 102 for simulated stack creation and rollback, 58 for simulated teardown, and 70 for stack progress. The console tests exercised mock errors and contract shapes. None verifies AWS credentials, current infrastructure or the contents of an application package.

Run the adjacent `verify-platform.cjs` with Node, Playwright and Chromium, passing the platform repository directory as its argument. Set CHROMIUM_PATH if the browser is installed separately. This additional check uses two loopback origins and loads the actual platform JavaScript with synthetic credentials. Chromium 138.0.7204.0 returned these observations.

| Test | Result |
|---|---|
| Signed GET with allowed preflight | OPTIONS and GET reached the mock, browser read 200 |
| Signed GET with visible denial | OPTIONS and GET reached the mock, browser read 403 |
| Signed PUT without permission in preflight | OPTIONS alone reached the mock, browser raised TypeError |
| Signed POST with no allow-origin on its final response | OPTIONS and POST reached the mock, browser raised the same TypeError |
| Twin backend unavailable | 501, zero requests to the mock |
| Raw byte digest / coerced string digest | false / true |
| Bootstrap and foundation static comparison | Both published hashes matched. One duplicate role name. |

The script asserts browser and twin behaviour and reports the role and template findings. It now explicitly fails when the signer hashes string-coerced binary input. See [replay evidence](evidence.md). No live AWS CORS or IAM conclusion follows from a loopback test.

[root]: https://github.com/SovereignWebsite/Site__Platform__AWS/tree/2b047f4c7461c013f84c309bf701b54f029d0f92
[admin]: https://github.com/SovereignWebsite/Site__Platform__AWS__Roles/tree/4b1c9582559dfacb1b8d2ce26b906c0c050f8009
[adminhome]: https://github.com/SovereignWebsite/Site__Platform__AWS__Roles/blob/4b1c9582559dfacb1b8d2ce26b906c0c050f8009/site/index.html
[access]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/access.js
[hosting]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/aa266cb011e1e9742784e4577e24591839c3ee92/docs/iam/admin-site/README.md
[main]: https://github.com/SovereignWebsite/Site__Platform__AWS/commit/e1b912ca6a6cceb614954b89ecfea37b0ee21c0b
[adminmain]: https://github.com/SovereignWebsite/Site__Platform__AWS__Roles/commit/75147f8e956bbe664e183af2897472a1e6c7a7c1
[pages]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/.github/workflows/pages.yml
[adminpages]: https://github.com/SovereignWebsite/Site__Platform__AWS__Roles/blob/4b1c9582559dfacb1b8d2ce26b906c0c050f8009/.github/workflows/pages.yml
[rules]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/CLAUDE.md
[adminrules]: https://github.com/SovereignWebsite/Site__Platform__AWS__Roles/blob/4b1c9582559dfacb1b8d2ce26b906c0c050f8009/CLAUDE.md
[abp]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/policy/abp.json
[signers]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/.github/ci/signers.mjs
[app]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/app.js#L180-L245
[roles]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/roles.js
[readme]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/README.md
[storeuse]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/app.js#L73-L167
[store]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/sealed-store.js
[setup]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/app.js#L298-L328
[config]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/config.js
[bootstrap]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/cloudformation/bootstrap.yaml
[plan]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/plan.js
[changes]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/app.js#L514-L630
[pins]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/plan.js#L116-L125
[sig]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/sigv4.js
[transport]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/transport.js
[s3]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/s3.js#L115-L185
[lambda]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/api/lambda-api.js
[lambdaView]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/consoles.js#L497-L539
[logs]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/api/logs-api.js
[later]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/roles-data.js#L447-L493
[guide]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/apply/index.html#L99-L162
[iam]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/iam/index.html#L186
[agentrole]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/cloudformation/bootstrap.yaml#L173-L199
[foundation]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/apply/foundation.json#L435-L465
[broad]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/apply/platform.json#L28-L66
[vaultPlan]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/docs/team/plan-vault-deploy.md
[board]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/docs/board/decisions.md#L66-L156
[vaultApi]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/api/vault-deploy.js
[draft]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/docs/cloudformation/vault/vault.yaml
[edge]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/docs/cloudformation/vault/vault.yaml#L292-L320
[customer]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/twin.js#L775-L832
[snapshot]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/docs/send/01-data-request.md
[coord]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/docs/team/to-a/2026-12-03__next-sgsend-bedrock-agentcore.md
[pack]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/docs/send/twin-pack-sgsend.md
[fixture]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/d2d1d35bc51c3589b9589035c17148bb96449628/site/twin/packs/sgsend.json
[lambdaWork]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/docs/team/to-a/2026-12-04__lambda-roles-and-twin.md
[flowa]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/poc/flow-a/flow-a.js
[flowb]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/poc/grant/grant.js#L198-L346
[envelope]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/poc/lib/envelope.mjs
[checker]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/poc/lib/request-checks.mjs#L7-L42
[c7]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/poc/lib/request-checks.mjs#L162-L189
[revoke]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/docs/licence-to-execute/2026-12-08__revoke-one-grant.md
[probes]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/consoles.js#L13-L115
[corsNote]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/45dd598b842529aba16b34338ffa8bc198e0a15e/docs/lambda/2026-11-23__02-cors.md
[corsPlan]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/plan.js#L83-L100
[index]: https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/index.html#L6
