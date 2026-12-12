# Browser deployment feasibility

12 December 2026 UTC | AWS Platform | cg-1.aws.conductor@dinis

**Try a direct CloudFormation change set from the browser with a pre-staged release first.** The existing management page permits the relevant AWS hosts. All 13 AWS preflight shapes tested passed. The main unknown is what the browser can read after a signed request. If the browser loses a response during execution, reconcile the change set and stack before retrying. A blocked response can conceal a completed change.

## Evidence and limits

The [probe](preflight.py) sent only HTTPS OPTIONS from this ChatGPT workspace with Origin `https://aws.platform.sovereignweb.site`, the requested method and header **names**. No user credentials, AWS account, resource identifiers, GitHub workflow or bucket were used. The resource paths contain synthetic names. This tests the HTTP preflight contract, independently of the deployed page's Content Security Policy (CSP). It does not test authentication, authorisation, service availability for a real resource, the requested action or its response.

| Endpoint | Requested method and headers | OPTIONS | Scope |
|---|---|---|---|
| STS global and eu-west-2 | POST S | 200 each | Signed Query calls |
| IAM global | POST S | 200 | Compatibility only. Keep administration separate |
| CloudFormation eu-west-2 and us-east-1 | POST S | 200 each | Create, describe and execute share this transport. No change set requested |
| Cloud Control us-east-1, Logs eu-west-2 | POST T | 200 each | JSON action names never sent |
| Lambda eu-west-2 configuration | GET S | 200 | Synthetic name |
| Lambda create, publish version, configure function URL | POST J | 200 each | Management API only |
| Lambda update code and update alias | PUT J | 200 each | No update sent |
| GitHub Actions workflow dispatch | POST G | 204 | Synthetic repository. Current AWS homepage CSP blocks this host |

S means `authorization,x-amz-date,x-amz-security-token`. J adds `content-type`. T adds `x-amz-target` to J. G means `authorization,content-type,x-github-api-version`. Each response allowed origin `*`, explicitly included the requested method and header names, and permitted the measured combination with browser credentials mode `omit`. Manually supplied authorisation still needs explicit allowance. The browser owns Host, Content-Length and Origin. Never attempt to set them in application code. The initial STS form POST for Google web identity differs from a signed STS Query call. It may skip preflight entirely but the response must still be readable.

The header shapes follow the existing [signer](https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/sigv4.js), [CloudFormation Query client](https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/api/cfn-api.js), [Logs](https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/api/logs-api.js) and [Lambda reader](https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/api/lambda-api.js). The Lambda write shapes are proposals.

## Reproduce

Run these commands from this directory. The first uses the Python standard library. The second needs Python Playwright with Chromium installed or `CHROMIUM` set to its executable path. Only the last command contacts the fixed public endpoints, via curl. Keep that step opt-in and outside CI.

```sh
python3 preflight.py
python3 preflight.py --browser
python3 preflight.py --probe
```

Chromium 138.0.7204.0 passed 14 synthetic allow cases and two negative controls on separate loopback origins. The local test serves the measured essential allow headers, with synthetic successful final responses. Omitting authorisation from an explicit allow list prevented the local PUT. Removing allow-origin only on the final response produced a browser TypeError after the local POST arrived. An additional exploratory wildcard-only header test in this Chromium build also sent the PUT. We require explicit authorisation per [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Headers). Do not rely on wildcard behaviour. Replay cannot demonstrate actual AWS response headers.

## A. Browser and AWS APIs

1. Reuse [the platform's two approvals and separate role sessions](https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/app.js#L558-L619). That code updates the platform stack in us-east-1. Add a scoped regional application planner for CREATE or UPDATE with an explicit region in both host and signature. Keep bootstrap separate. First approve creation of the change set, which is itself an AWS write. Inspect all pages and reject unknown combinations, privilege expansion or unapproved replacement. Bind the second approval to the returned change-set ARN, account, region, artefact and template digests. Re-read before execution. Retain the refusal on incomplete results.
2. Prefer a pre-staged signed manifest and versioned objects. Lambda limits the direct ZIP to 50 MB and the total extracted code, layers and runtime to 250 MB. Inline base64 adds roughly one third before browser copies. Use a same-region [S3 object version](https://docs.aws.amazon.com/lambda/latest/api/API_FunctionCode.html) and validate both the compressed and expanded sizes. [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) and [CloudFormation limits](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateChangeSet.html) are separate. TemplateBody stops at 51,200 bytes, TemplateURL at a 1 MB template.
3. **S3 remains untested.** Only a specific bucket can answer its own [CORS policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors.html). For an optional upload, test an approved regional staging bucket with only the management origin, required methods and the exact SDK headers, including signed payload hash and any checksum headers. Expose version ID and required checksum response headers. Never use a vault-data bucket for staging. The current signer takes a string body. An offline Node 24 test called its S3 signer with fixture values, a reserved .invalid host and Uint8Array.of(80,75,3,4,0,255). The returned payload hash matched the comma-separated text and differed from SHA-256 of the six bytes. No request was sent. Prove byte-for-byte ZIP handling in a separate adapter before any browser PUT. Avoid cross-region redirects.
4. The [homepage CSP](https://github.com/SovereignWebsite/Site__Platform__AWS/blob/2b047f4c7461c013f84c309bf701b54f029d0f92/site/index.html#L6) admits HTTPS AWS commercial service hosts. A Lambda function URL on `*.on.aws` is a separate data plane and outside that allow list. Use an exact approved health origin on a dedicated page, or execute smoke tests through the protected runner. [Configure CORS once](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html) to avoid duplicate allow-origin headers from Lambda and the application. No live health call was made.
5. After owner approval, begin with signed metadata on a synthetic deployment. Record browser, region, status, request ID and redacted results for both success and denied calls. Test no-change, failed update, unreadable final response and interrupted polling. Correlate using client tokens and stack events before repeating writes. Restore an approved previous alias only after validating its version and storage compatibility.

## B. Browser and an existing runner

The public [dispatch endpoint](https://docs.github.com/en/rest/actions/workflows#create-a-workflow-dispatch-event) accepts the preflight. Google login alone confers no GitHub permission. Keep the Actions write credential outside the browser. First use a reviewed, protected workflow with a manual GitHub approval surface or a narrow authenticated dispatch adapter. The workflow must exist on the [default branch](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch). Restrict the selected ref, verify its resolved SHA and the plan signature, and reject arbitrary workflows, scripts, role ARNs and URLs. Use [GitHub OIDC](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws) with exact audience and subject for the protected environment, branch rules and a separate deploy role.

Use the same change-set and second-approval contract as A. Correlate plan digest, run ID and change-set ARN. Return only redacted progress and results. A skipped deployment job must fail verification even when the overall workflow is green. Never substitute a teardown workflow. No dispatch, live browser deployment, credential exchange, IAM change or resource creation was exercised.
