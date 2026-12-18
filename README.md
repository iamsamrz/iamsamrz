[![Visit my portfolio — offshore wind turbines over a dark navy sea with subtle network lines](assets/offshore-wind-banner.jpg)](https://www.samzemeer.com/)

# Samar Zemeer

**Senior Network & Automation Architect · OT/ICS, telecom, and critical infrastructure**

I design and govern operational networks for offshore energy and utilities. I work across industrial network segmentation, telecom transport, SCADA/DCS connectivity, and IT/OT integration. My public work focuses on making network changes easier to validate, rehearse, and audit.

[Portfolio and case studies](https://www.samzemeer.com/) · [LinkedIn](https://www.linkedin.com/in/samarzemeer/) · [GitHub projects](https://github.com/iamsamrz?tab=projects)

## Current work

### [Empire Wind · Equinor](https://www.samzemeer.com/#my-role)

I lead OT network and telecom architecture and own the OT cybersecurity workstream. My work spans offshore and onshore connectivity, network resilience, segmentation, and translating NERC CIP and IEC 62443 requirements into engineering and acceptance criteria.

### [Network Automation & Cutover Lab](https://github.com/users/iamsamrz/projects/2/views/1?pane=info)

I build open tools that trace a fictional two-site change from planning and rollback through recovery, closeout, and post-closeout monitoring. The [interactive walkthrough](https://www.samzemeer.com/#restore-closeout-demo) shows the decision and supporting evidence for each scenario.

## Selected public tools

- **[Network Cutover Lab](https://github.com/iamsamrz/network-cutover-lab)**

  Replays **PROCEED → HOLD → ROLL BACK** and exports the decision timeline and verification records. The verified AMD64 and ARM64 runs produced 20 matching report files.

  [Docker quickstart](https://github.com/iamsamrz/network-cutover-lab#run-the-lab-with-docker) · [Verified runs and reports](https://github.com/iamsamrz/network-cutover-lab/actions/runs/50344405841)

- **[Network Automation Monitor](https://github.com/iamsamrz/network-automation-monitor)**

  Checks public endpoints and replay reports. Triage produces Markdown and JSON findings with a next step for each failure.

  [Four verified triage scenarios](https://github.com/iamsamrz/network-automation-monitor/actions/runs/50351796149)

- **[Network Inventory Validator](https://github.com/iamsamrz/network-inventory-validator)**

  Validates inventory CSVs and flags handover changes outside the approved scope.

  [Live handover comparison](https://www.samzemeer.com/#handover-demo)

- **[Network Change Evidence Pack](https://github.com/iamsamrz/network-change-evidence-pack)**

  Turns a YAML change plan into a checklist with before and after checks, evidence to capture, and rollback criteria.

  [Live Evidence Pack demo](https://www.samzemeer.com/#evidence-pack-demo)

- **[Network Handover Redactor](https://github.com/iamsamrz/network-handover-redactor)**

  Masks sensitive inventory fields consistently across snapshots so ownership changes remain visible.

  [Live redaction demo](https://www.samzemeer.com/#handover-redactor-demo)

- **[NetBox Import Preflight](https://github.com/iamsamrz/netbox-import-preflight)**

  Checks spreadsheet CSVs before import and converts Excel exports to UTF-8.

  [Live import demo](https://www.samzemeer.com/#netbox-import-preflight-demo)

## Systems I work across

<!-- Technology marks from Devicon. See assets/technology-icons/LICENSE.devicon. -->
<p>
<a href="https://docs.python.org/3/"><img src="assets/technology-icons/python.svg" width="32" height="32" alt="Python"></a>
<a href="https://docs.docker.com/"><img src="assets/technology-icons/docker.svg" width="32" height="32" alt="Docker"></a>
<a href="https://docs.github.com/en/actions"><img src="assets/technology-icons/githubactions.svg" width="32" height="32" alt="GitHub Actions"></a>
<a href="https://netboxlabs.com/docs/netbox/"><img src="assets/technology-icons/netbox.svg" width="32" height="32" alt="NetBox"></a>
</p>

- **Industrial networking** — SCADA/DCS connectivity, resilient networks, segmentation, and IT/OT integration.
- **Telecom** — offshore-to-onshore connectivity, fiber transport, and offshore communications.
- **Engineering automation** — Python, NetBox, Docker, and GitHub Actions for repeatable checks and reproducible evidence.
- **Operations** — observability, cutover and rollback planning, and operational handover.

<details>
<summary>Project tests, releases, licenses, and coverage</summary>

[**Network Inventory Validator**](https://github.com/iamsamrz/network-inventory-validator) [![Tests](https://github.com/iamsamrz/network-inventory-validator/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/iamsamrz/network-inventory-validator/actions/workflows/tests.yml) [![Latest release](https://img.shields.io/github/v/release/iamsamrz/network-inventory-validator?label=latest%20release)](https://github.com/iamsamrz/network-inventory-validator/releases/latest) [![License: MIT](https://img.shields.io/badge/license-MIT-blue)](https://github.com/iamsamrz/network-inventory-validator/blob/main/LICENSE) [![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776AB?logo=python&logoColor=white)](https://github.com/iamsamrz/network-inventory-validator#quick-start) [![Branch coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fiamsamrz%2Fnetwork-inventory-validator%2Fcoverage-badge%2Fcoverage-badge.json&cacheSeconds=300)](https://github.com/iamsamrz/network-inventory-validator/actions/workflows/tests.yml?query=branch%3Amain)

[**Network Change Evidence Pack**](https://github.com/iamsamrz/network-change-evidence-pack) [![CLI tests](https://github.com/iamsamrz/network-change-evidence-pack/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/iamsamrz/network-change-evidence-pack/actions/workflows/tests.yml) [![Latest release](https://img.shields.io/github/v/release/iamsamrz/network-change-evidence-pack?label=release)](https://github.com/iamsamrz/network-change-evidence-pack/releases/latest) [![License: MIT](https://img.shields.io/github/license/iamsamrz/network-change-evidence-pack?label=license)](https://github.com/iamsamrz/network-change-evidence-pack/blob/main/LICENSE) [![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue)](https://github.com/iamsamrz/network-change-evidence-pack#quick-start) [![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fiamsamrz%2Fnetwork-change-evidence-pack%2Frefs%2Fheads%2Fcoverage-badge%2Fcoverage-badge.json)](https://github.com/iamsamrz/network-change-evidence-pack/actions/workflows/tests.yml)

[**Network Handover Redactor**](https://github.com/iamsamrz/network-handover-redactor) [![Tests](https://github.com/iamsamrz/network-handover-redactor/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/iamsamrz/network-handover-redactor/actions/workflows/tests.yml) [![Latest release](https://img.shields.io/github/v/release/iamsamrz/network-handover-redactor?label=release)](https://github.com/iamsamrz/network-handover-redactor/releases/latest) [![License: MIT](https://img.shields.io/github/license/iamsamrz/network-handover-redactor?label=license)](https://github.com/iamsamrz/network-handover-redactor/blob/main/LICENSE) [![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue)](https://github.com/iamsamrz/network-handover-redactor#quick-start) [![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fiamsamrz%2Fnetwork-handover-redactor%2Frefs%2Fheads%2Fcoverage-badge%2Fcoverage-badge.json&style=flat)](https://github.com/iamsamrz/network-handover-redactor/actions/workflows/tests.yml)

[**NetBox Import Preflight**](https://github.com/iamsamrz/netbox-import-preflight) [![Tests](https://github.com/iamsamrz/netbox-import-preflight/actions/workflows/tests.yml/badge.svg?branch=main&event=push)](https://github.com/iamsamrz/netbox-import-preflight/actions/workflows/tests.yml) [![Latest release](https://img.shields.io/github/v/release/iamsamrz/netbox-import-preflight?label=release)](https://github.com/iamsamrz/netbox-import-preflight/releases/latest) [![MIT license](https://img.shields.io/github/license/iamsamrz/netbox-import-preflight)](https://github.com/iamsamrz/netbox-import-preflight/blob/main/LICENSE) [![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB)](https://github.com/iamsamrz/netbox-import-preflight#quick-start) [![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fiamsamrz%2Fnetbox-import-preflight%2Fcoverage-badge%2Fcoverage-badge.json)](https://github.com/iamsamrz/netbox-import-preflight/actions/workflows/tests.yml)

</details>

<details>
<summary>GitHub activity</summary>

[![Six months of GitHub contributions, June to December 2026](assets/github-contributions.svg)](https://github.com/iamsamrz#contribution-graph)

</details>
