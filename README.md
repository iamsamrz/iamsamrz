# Samar Zemeer

**Senior Network & Automation Architect · OT/ICS, telecom, and critical infrastructure**

I design and govern networks for offshore energy and utilities. My work spans industrial network segmentation, telecom transport, SCADA/DCS connectivity, and IT/OT integration.

I work on OT/ICS and telecom architecture for Equinor’s Empire Wind program, with a focus on network resilience and requirements such as NERC CIP and IEC 62443.

- **Network architecture** — resilient industrial networks, segmentation, and telecom transport
- **Automation** — Python validation of design inventories and repeatable engineering checks
- **Operations** — SCADA/DCS connectivity, observability, and operational handover

## Network cutover restore walkthrough

[**Follow a two-site restore from approval to closeout**](https://github.com/iamsamrz/network-cutover-restore-closeout-gate/tree/main/docs/two-site). The walkthrough shows how I use Python tools to verify an approved baseline, track site health, and decide when a change ticket can close. It includes fictional inputs and sample reports for a successful closeout, a newer snapshot that needs review, and stale optics that keep the ticket open.

[Try the live two-site closeout demo](https://www.samzemeer.com/#restore-closeout-demo). Choose healthy evidence or stale Site B optics and compare the decisions.

## Network inventory validation

[**Network Inventory Validator**](https://github.com/iamsamrz/network-inventory-validator) [![Tests](https://github.com/iamsamrz/network-inventory-validator/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/iamsamrz/network-inventory-validator/actions/workflows/tests.yml) [![Latest release](https://img.shields.io/github/v/release/iamsamrz/network-inventory-validator?label=latest%20release)](https://github.com/iamsamrz/network-inventory-validator/releases/latest) [![License: MIT](https://img.shields.io/badge/license-MIT-blue)](https://github.com/iamsamrz/network-inventory-validator/blob/main/LICENSE) [![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776AB?logo=python&logoColor=white)](https://github.com/iamsamrz/network-inventory-validator#quick-start) [![Branch coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fiamsamrz%2Fnetwork-inventory-validator%2Fcoverage-badge%2Fcoverage-badge.json&cacheSeconds=300)](https://github.com/iamsamrz/network-inventory-validator/actions/workflows/tests.yml?query=branch%3Amain)

A Python command-line tool that checks CSV inventories for duplicate site IDs, missing owners, and malformed rows.

The [handover comparison demo](https://github.com/iamsamrz/network-inventory-validator#compare-handover-inventories) shows what changed between two site inventory exports, including added sites, removed sites, and ownership changes. [Try the live interactive demo](https://www.samzemeer.com/#handover-demo) on my portfolio.

## Network change evidence

[**Network Change Evidence Pack**](https://github.com/iamsamrz/network-change-evidence-pack) [![CLI tests](https://github.com/iamsamrz/network-change-evidence-pack/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/iamsamrz/network-change-evidence-pack/actions/workflows/tests.yml) [![Latest release](https://img.shields.io/github/v/release/iamsamrz/network-change-evidence-pack?label=release)](https://github.com/iamsamrz/network-change-evidence-pack/releases/latest) [![License: MIT](https://img.shields.io/github/license/iamsamrz/network-change-evidence-pack?label=license)](https://github.com/iamsamrz/network-change-evidence-pack/blob/main/LICENSE) [![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue)](https://github.com/iamsamrz/network-change-evidence-pack#quick-start) [![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fiamsamrz%2Fnetwork-change-evidence-pack%2Frefs%2Fheads%2Fcoverage-badge%2Fcoverage-badge.json)](https://github.com/iamsamrz/network-change-evidence-pack/actions/workflows/tests.yml)

A Python CLI that turns YAML network change plans into Markdown checklists with before and after checks, evidence to capture, and rollback criteria.

[Try the live Evidence Pack demo](https://www.samzemeer.com/#evidence-pack-demo) with the fictional switch uplink migration plan.

## Network handover redaction

[**Network Handover Redactor**](https://github.com/iamsamrz/network-handover-redactor) [![Tests](https://github.com/iamsamrz/network-handover-redactor/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/iamsamrz/network-handover-redactor/actions/workflows/tests.yml) [![Latest release](https://img.shields.io/github/v/release/iamsamrz/network-handover-redactor?label=release)](https://github.com/iamsamrz/network-handover-redactor/releases/latest) [![License: MIT](https://img.shields.io/github/license/iamsamrz/network-handover-redactor?label=license)](https://github.com/iamsamrz/network-handover-redactor/blob/main/LICENSE) [![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue)](https://github.com/iamsamrz/network-handover-redactor#quick-start) [![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fiamsamrz%2Fnetwork-handover-redactor%2Frefs%2Fheads%2Fcoverage-badge%2Fcoverage-badge.json&style=flat)](https://github.com/iamsamrz/network-handover-redactor/actions/workflows/tests.yml)

A Python CLI that masks selected inventory fields consistently across CSV snapshots so reviewers can compare changes such as site ownership.

[Try the live Handover Redactor demo](https://www.samzemeer.com/#handover-redactor-demo) with the two fictional inventory snapshots.

## NetBox CSV imports

[**NetBox Import Preflight**](https://github.com/iamsamrz/netbox-import-preflight) [![Tests](https://github.com/iamsamrz/netbox-import-preflight/actions/workflows/tests.yml/badge.svg?branch=main&event=push)](https://github.com/iamsamrz/netbox-import-preflight/actions/workflows/tests.yml) [![Latest release](https://img.shields.io/github/v/release/iamsamrz/netbox-import-preflight?label=release)](https://github.com/iamsamrz/netbox-import-preflight/releases/latest) [![MIT license](https://img.shields.io/github/license/iamsamrz/netbox-import-preflight)](https://github.com/iamsamrz/netbox-import-preflight/blob/main/LICENSE) [![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB)](https://github.com/iamsamrz/netbox-import-preflight#quick-start) [![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fiamsamrz%2Fnetbox-import-preflight%2Fcoverage-badge%2Fcoverage-badge.json)](https://github.com/iamsamrz/netbox-import-preflight/actions/workflows/tests.yml)

A Python CLI that checks spreadsheet CSVs before a NetBox import and converts files such as Windows-1252 Excel exports into UTF-8, comma-delimited CSVs.

[Try the live NetBox Import Preflight demo](https://www.samzemeer.com/#netbox-import-preflight-demo) with the fictional Excel CSV.

[Portfolio and case studies](https://www.samzemeer.com/)
