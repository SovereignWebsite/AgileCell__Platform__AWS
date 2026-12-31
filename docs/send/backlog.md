# Proposed delivery order

12 December 2026 · Suggested reviewers below have no new assignments. The keeper maintains the shared board. These proposals replace the draft edits to board, backlog, membership and status files. No card is closed by this review.

**First milestone** is one safely filtered regional inventory result. Rehearse the same contract for Claude and ChatGPT. The initial map should follow Dinis's description of the information he wants to see. Building and testing the application can proceed separately.

| ID | Priority | Proposal and review contact | Depends on | Acceptance |
|---|---|---|---|---|
| AWS-01 | P0 | Check the [source map](README.md) · ChatGPT conductor | None | Headers, repositories, snapshots and reported results have identifiable evidence and limits. |
| AWS-02 | P0 | Replay the [offline lab](review/README.md) · ChatGPT conductor | AWS-01 | Both session labels, filtered discovery, a gap, a failed grant, a successful deployment, tamper rejection and rollback have reproducible tests. |
| AWS-03 | P0 | Independent integration review · AWS keeper | AWS-02 | Review exact heads, reconcile findings with IAM, Signing and Security, scan the proposed integration tree, verify authorship and describe signed integration. |
| AWS-04 | P0 | [Pending joiner](../../site/factory/dinis-cruz/cg-1/aws/now.md) · Maestro and Governance | AWS-01 | Validate provider-specific session reference, custody, key commit, licence naming it, ledger halt and supersession. No inference from a roster or owner sign-in. |
| AWS-08 | P0 | Filtered discovery · platform dev, IAM and broker reviewers | AWS-02 | Fix the region and resource filter at the executor. Test continuation, unknown names, count gaps, denied raw output, session key binding, expiry, concurrent replay and durable consumption. Obtain Security verdict. |
| AWS-05 | P0 | Confirm two targets privately · Dinis | AWS-01 | First read has a named account alias, region, approved names and fields. Pilot separately has one User Lambda, a US region, retained regional data bucket, isolated data, exact release and a documented relationship to the existing platform-account decision. |
| AWS-06 | P0 | Bootstrap and role ownership · IAM review | AWS-01 | Neither clean nor v2.3b inventories widen the grant role or collide. Verify both subjects, role chain, boundary, pass-role, negative tests and rollback. No v3.1 apply pending resolution. |
| AWS-10 | P0 | First read and mapping input · owner, existing AWS dev and QA | AWS-03, AWS-04, AWS-05, AWS-08 | Check the actual read role independently of deployment bootstrap. After specific authorisation, capture one redacted result, coverage, expiry and replay refusal per session. Validate display requirements with Dinis. Never reuse a grant across providers. |
| AWS-07 | P0 | [User candidate](candidate.json) · ChatGPT conductor, Dinis to Send | AWS-01 | Validate pinned User source, then produce a reviewed build with transitive lock, code and dependency byte digests, regional versions, sizes and provenance. Test cold start, route authorisation without Admin, isolated storage and denial. Source review alone stays non-deployable. |
| AWS-09 | P1 | Browser and controlled adapters · ChatGPT conductor and platform review | AWS-06, AWS-07 | One release contract, immutable input, exact change-set review and independent readback on both paths. Fail on CORS uncertainty, binary mismatch, policy drift, cancelled job and denied changes. Never retry an ambiguous write automatically. |
| AWS-11 | P1 | Pilot and recovery · owner, AWS and Send QA | AWS-09, AWS-10 | Separate approvals for each change, grant, spend and synthetic write. Demonstrate health, limits, encrypted test round trip, metrics, update and approved rollback while preserving data. |
| AWS-12 | P2 | Reuse · Workshop, Lambda Base and DevRel review | AWS-11 | Apply the same review and evidence contract to a second app and regional bucket. Demonstrate recovery and accessible documentation. |
