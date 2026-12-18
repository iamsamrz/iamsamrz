# HOLD evidence

- Site B routing neighbor: pending

Evidence Verifier reproduced the recorded decision with no differences.

[Source verification run](https://github.com/iamsamrz/network-cutover-lab/actions/runs/50344405841) · [Full public report ZIP](https://www.samzemeer.com/reports/docker-replay/public-replay-amd64.zip)

## Decision report

```json
{
  "decision": "hold",
  "evaluated_at": "2026-12-20T03:34:00+00:00",
  "rollback_deadline": "2026-12-20T03:35:00+00:00",
  "reasons": [
    "Site B routing neighbor: pending"
  ]
}
```

## Evidence Verifier record

```json
{
  "schema_version": 1,
  "hash_algorithm": "sha256",
  "status": "verified",
  "recorded_decision": "hold",
  "replayed_decision": "hold",
  "evaluated_at": "2026-12-20T03:34:00+00:00",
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
      "sha256": "c7bb8509b21ef7565e098cc5efa2fb0016257cab1546204ce2225f2f5f52bf74"
    },
    "recorded": {
      "name": "recorded.json",
      "sha256": "97fcd8f731438ba78ec1e2bef1ade5977286dd5b6a0afbf730a77e61112254ed"
    },
    "engine": {
      "name": "engine.py",
      "sha256": "ebb6570f8e1aa01ea2d75de16f8fb3b6ae9c1ea3a5816d9bd1e25b1692dc45ae"
    }
  }
}
```
