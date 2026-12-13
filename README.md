# Samar Zemeer

**Senior Network & Automation Architect · OT/ICS, telecom, and critical infrastructure**

I design and govern networks for offshore energy and utilities. My work spans industrial network segmentation, telecom transport, SCADA/DCS connectivity, and IT/OT integration.

I work on OT/ICS and telecom architecture for Equinor’s Empire Wind program, with a focus on network resilience and requirements such as NERC CIP and IEC 62443.

- **Network architecture** — resilient industrial networks, segmentation, and telecom transport
- **Automation** — Python validation of design inventories and repeatable engineering checks
- **Operations** — SCADA/DCS connectivity, observability, and operational handover

## Network inventory validation

[**Network Inventory Validator**](https://github.com/iamsamrz/network-inventory-validator) is a Python command-line tool that checks CSV inventories for duplicate site IDs, missing owners, and malformed rows.

This small Python example catches duplicate site IDs and missing owners before a network inventory is handed over to operations. It runs with the standard library and uses fictional records.

```python
from collections import Counter

sites = [
    {"site_id": "demo-01", "owner": "Network Operations"},
    {"site_id": "demo-02", "owner": ""},
    {"site_id": "demo-01", "owner": "Field Engineering"},
]

counts = Counter(site["site_id"] for site in sites)
issues = [
    f"{site_id}: duplicate site ID"
    for site_id, count in counts.items()
    if count > 1
]
issues.extend(
    f"{site['site_id']}: missing owner"
    for site in sites
    if not site["owner"].strip()
)

if issues:
    raise SystemExit("\n".join(issues))

print("Inventory passed validation.")
```

[Portfolio and case studies](https://www.samzemeer.com/)
