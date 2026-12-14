# Proposed risk treatment and validation

This is a portfolio extension of Ahmed Elsayed's March 12, 2026 academic risk-assessment memo. The original memo assigned subjective breach-cost and likelihood scores and ranked four systems. It did not specify control designs, test results, asset owners, residual scores or formal acceptance thresholds. The following measures are recommendations, not implemented or tested controls.

| Priority / system | Proposed controls | Proposed verification |
| --- | --- | --- |
| 1 — DMZ web server (63) | Review exposed services, timely patching, TLS, firewall segmentation, least-privilege service accounts, logging and backup | Authorized configuration review, vulnerability retest, verify permitted web traffic and denied internal paths |
| 2 — Internal file server (45) | Review access groups and SMB/NTFS permissions, patching, endpoint protection, protected backups and recovery procedures | Test least-privilege access with separate accounts, monitor access events, verify restoration of a controlled test file |
| 3 — Hardware-based spam filter firewall (32) | Verify firmware/support status, management access, filtering configuration, update process, logging and resilience | Review management reachability, use approved harmless test messages to validate policy, document availability and escalation |
| 4 — Internal print server (6) | Review driver and spooler configuration, patching and permitted clients; disable unnecessary functions | Verify authorized print workflow, restricted access and relevant event logs |

## Risk management workflow

1. Confirm inventory, business impact and owners.
2. Validate assumptions with system configuration, incident history and actual exposure.
3. Agree treatment priority, control owner, target completion and acceptance criteria.
4. Test controls in an authorized environment and record evidence.
5. Reassess both inputs and calculate residual risk using agreed assumptions.
6. Escalate unresolved risk to the accountable owner for a decision.

The score is a prioritization aid, not a financial-loss estimate, breach probability, CVSS rating or certification. No residual-risk values are supplied because no control implementation or measured change is documented.
