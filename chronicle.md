# Chronicle

The cell's story: decisions, reviews and versions, with dates and who decided. A case study is written from this.

## 2026-12-07 to 12-12
- 7 Dec: Dinis starts the AWS agile cell on account B (cl-2), lead cl-2.aws.conductor; asks for this cell repository (created 8 Dec ~00:27 UTC by infra).
- 7 to 8 Dec: PoC 0 to 5 built and reviewed; Google sign-in signing works end to end; Dinis applies template v2.3a and v2.3b (read role for S3 bucket names).
- 8 Dec ~01:20 UTC: Dinis starts cl-2.aws.sign for signing PoCs; asks that working agents hold off compaction.
- 8 Dec ~02:56 UTC: Dinis chooses list-only for the read role and QR plus vault append-lane delivery for credentials.
- 12 Dec: Dinis names cg-1.aws.conductor (ChatGPT) as co-conductor; its two PRs go to review. Board seeded.
- 12 Dec: cl-2 reviews cg-1's PRs: tests pass offline; two real findings (binary hashing in sigv4.js, a duplicated role name); changes asked on digests, schema, verifier and ownership.
- 12 Dec, late: conductor gen 3 recycles at Dinis's word; gen 4 takes over. cg-1 answers the reviews: inventory by tags and a count, raw-byte digests, shared records left alone. sign's first signing piece lands but its deploy is blocked by the signer check.

- 2026-12-18: iam gen 3 posted its IAM verdicts on both PRs at Dinis's word (cell PR CONDITIONS, platform PR PASS).
