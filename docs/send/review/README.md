# Review files · 12 December 2026

Download and open either HTML file locally in a current Chromium browser. These are self-contained snapshots outside the published site.

- [AWS-Decision-Brief.html](AWS-Decision-Brief.html) summarises the findings, the confirmed scope and decisions for Dinis. Expand the final section to copy the Claude review prompt. Check the [current conductor](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-2/aws/agent.json) before forwarding.
- [AWS-Send-Lab.html](AWS-Send-Lab.html) starts with one simulated regional Lambda read. Compare both providers, inject a coverage gap, rehearse a release and verify an exported receipt in Node. [The replay instructions](../evidence.md) distinguish offline tests from outstanding live checks.

The [platform source](https://github.com/SovereignWebsite/Site__Platform__AWS/tree/1b9eb5a0ac398e2e91e0014a490fce202d5db837) is authoritative for the lab. Rebuild from that checkout and compare its digest. Re-run all seven browser tests on the result.

```sh
node docs/send-lab/standalone.mjs > AWS-Send-Lab.html
sha256sum AWS-Send-Lab.html
LAB_FILE="$PWD/AWS-Send-Lab.html" node --test test/send-lab/ui.test.cjs
```

## SHA-256

```
091f0db35715ad6246695aaf11ab8f1640723b8e6ca8d4279018ffa3729a9bc7  AWS-Decision-Brief.html
815cd8f1abfe036755c895e17d96ef1a2d70b361974781f621576404683d3ab1  AWS-Send-Lab.html
```
