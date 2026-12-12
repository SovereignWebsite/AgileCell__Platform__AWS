# Offline review copies | 12 December 2026

Download the two HTML files and open them locally in a current Chromium browser. No package installation is required. These are frozen review copies, stored outside the published site.

- [AWS-Decision-Brief.html](AWS-Decision-Brief.html) is the executive page with the actual PR links, review instructions and specialist prompts added. Open the sections under “Start the reviews” to copy them. The research snapshot is [105e3d19](https://github.com/SovereignWebsite/AgileCell__Platform__AWS/commit/105e3d1917d9ddd091056cfb7b4d831c61e0d563).
- [AWS-Send-Lab.html](AWS-Send-Lab.html) contains the offline browser lab in one file. It includes the AWS Platform code for Plans, SigV4 and LambdaApi and the new simulation. It does not contain credentials or make API calls.

The lab source of record is [platform commit 53b34642](https://github.com/SovereignWebsite/Site__Platform__AWS/tree/53b346423fe3200273b8e8d74975dfbdbea7d5f9). To regenerate this snapshot from that exact platform checkout, use this command and compare the output with the digest below.

```sh
node docs/send-lab/standalone.mjs > AWS-Send-Lab.html
sha256sum AWS-Send-Lab.html
```

The snapshot passed the same five offline Playwright journeys as the source. Do not edit generated lab code here. Review the current heads in both PRs, including any commits added since these source revisions. Each head requires its own checks before integration.

## SHA-256

```
9c2eb07566338101d73b4b6fd722048fa7f31759965f1bb5fdc2abd3b7a18183  AWS-Decision-Brief.html
640a4e4f21d61cde44e494c4152a685f4be94eb7d21b4c0adb6c051bafbca177  AWS-Send-Lab.html
```
