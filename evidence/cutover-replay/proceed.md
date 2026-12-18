# PROCEED evidence

- All checks passed, the plan fits, and the rollback rehearsal restored the baseline.

Evidence Verifier reproduced the recorded decision with no differences.

[Source verification run](https://github.com/iamsamrz/network-cutover-lab/actions/runs/50344405841) · [Full public report ZIP](https://www.samzemeer.com/reports/docker-replay/public-replay-amd64.zip)

## Decision report

```json
{
  "decision": "proceed",
  "evaluated_at": "2026-12-20T03:31:00+00:00",
  "rollback_deadline": "2026-12-20T03:35:00+00:00",
  "reasons": [
    "All checks passed, the plan fits, and the rollback rehearsal restored the baseline."
  ]
}
```

## Evidence Verifier record

```json
{
  "schema_version": 1,
  "hash_algorithm": "sha256",
  "status": "verified",
  "recorded_decision": "proceed",
  "replayed_decision": "proceed",
  "evaluated_at": "2026-12-20T03:31:00+00:00",
  "differences": [],
  "files": {
    "plan": {
      "name": "planner-report.json",
      "sha256": "421a88c6894f5a5de7f6ebbf8f886f118f7cef7de14acce6c5902930ecdae6df"
    },
    "rollback": {
      "name": "rollback-report.json",
      "sha256": "b88a6015d154afdadd32c31b9e7def435930ff4378e307db3017bcda34c296e2"
    },
    "checks": {
      "name": "checks.json",
      "sha256": "472671db4afb4fba0a2a4b0909085ed9231217ad7f720b9fd5dd46c9b9615b47"
    },
    "recorded": {
      "name": "recorded.json",
      "sha256": "74976a6f56969ddec7bf5e0196d176611516496fd12d44cf77a996cc3943d153"
    },
    "engine": {
      "name": "engine.py",
      "sha256": "ebb6570f8e1aa01ea2d75de16f8fb3b6ae9c1ea3a5816d9bd1e25b1692dc45ae"
    }
  }
}
```
