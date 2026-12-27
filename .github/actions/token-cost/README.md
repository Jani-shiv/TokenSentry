# TokenSentry PR Token Cost Action

Comments the approximate prompt-token cost of files changed in a PR, so
AI-context bloat is visible in review. Estimate: ~4 chars/token (labelled approx).

## Use in your repo
Copy this folder to `.github/actions/token-cost/`, then add a workflow:

```yaml
on: pull_request
permissions:
  pull-requests: write
  contents: read
jobs:
  token-cost:
    runs-on: ubuntu-latest
    steps:
      - uses: ./.github/actions/token-cost
```
