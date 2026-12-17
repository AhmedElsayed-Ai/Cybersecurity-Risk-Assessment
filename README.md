# Cybersecurity Risk Assessment | Business Impact & Risk Prioritization

**Ahmed Elsayed · triOS College · Academic security risk assessment · March 12, 2026**

[Ahmed Elsayed — Personal Website & Technical Portfolio](https://ahmedelsayed-ai.github.io/AhmedElsayed-Ai/)

A practical academic case study applying a simplified risk-scoring method to four organizational system types. It demonstrates how business impact and estimated likelihood can guide prioritization when security resources are limited.

## Project at a glance

| 4 systems assessed | 2 scoring factors | 1–10 input scale | 4 ranked priorities |
| :---: | :---: | :---: | :---: |

**Focus:** Security Risk Assessment · Business Impact Analysis · Threat Likelihood · Asset Prioritization · Risk Treatment Planning · Technical Reporting

## Phase 1 — Assessment methodology

The original two-page memo uses:

**Risk = Cost of a Security Breach × Likelihood of Occurrence**

Both inputs are assigned values from 1 to 10. The product ranges from 1 to 100. These are subjective academic estimates; the cost factor is not a monetary amount, and the likelihood factor is not a measured probability.

## Phase 2 — Asset analysis and scoring

| Priority | System | Breach cost | Likelihood | Risk score |
| ---: | --- | ---: | ---: | ---: |
| 1 | Web Server in the DMZ | 7 | 9 | **63** |
| 2 | Internal File Server | 9 | 5 | **45** |
| 3 | Hardware-Based Spam Filter Firewall | 8 | 4 | **32** |
| 4 | Internal Print Server | 2 | 3 | **6** |

### Original assessment rationale

- **DMZ web server:** public-facing information service; compromise could affect reputation and operations. Public exposure motivates the highest likelihood estimate.
- **Internal file server:** important operational and potentially sensitive data; high business impact from disruption or data loss. Internal threats and malware motivate a moderate likelihood estimate despite lack of public exposure.
- **Hardware-based spam filter firewall:** compromise or failure could allow malicious email into the network. Security-oriented design does not eliminate vulnerability risk.
- **Internal print server:** lower critical-information exposure and business impact in the scenario; outdated services remain a potential source of vulnerability.

The original memo prioritizes the web server first even though the file server has the higher estimated breach cost. This illustrates the importance of considering both scoring factors.

## Phase 3 — Risk matrix

![Risk matrix with four ranked assets and their cost and likelihood scores](assets/risk-matrix.svg)

The matrix was created for this portfolio from the original scores. The numbered markers represent priority order. The source does not define formal low, medium, high or critical thresholds; no arbitrary severity classification has been added.

[Risk register (CSV)](evidence/risk-register.csv)

## Phase 4 — Proposed treatment and validation

The following is a new portfolio extension, not a claim that controls were implemented in the original assignment.

| System | Proposed treatment focus | Proposed validation |
| --- | --- | --- |
| DMZ web server | Exposure review, patching, TLS, segmentation, logging and recovery | Authorized configuration assessment, vulnerability retest and access-policy verification |
| Internal file server | Least privilege, SMB/NTFS permissions, protected backups and endpoint security | Separate-account access tests, controlled file restoration |
| Spam filter firewall | Firmware, management access, filtering, logging and availability | Approved filtering tests, management access review and resilience verification |
| Print server | Patch and spooler configuration, permitted clients | Authorized print workflow and access review |

[Detailed treatment and verification plan](docs/risk-treatment-and-validation.md)

## Phase 5 — Reproducible scoring

The Python utility reads the original four score pairs from the CSV, validates the input range, calculates the products, ranks the assets and checks the results against the stored values.

```bash
python scripts/rank_risks.py
```

The utility was added during portfolio preparation, not submitted in the original assignment. The expected ranking is the table above. No third-party Python packages are required.

[Python scoring utility](scripts/rank_risks.py)

## Evidence and documentation

- [Structured risk register](evidence/risk-register.csv)
- [Visual risk matrix](assets/risk-matrix.svg)
- [Proposed treatment and validation](docs/risk-treatment-and-validation.md)
- [Scoring utility](scripts/rank_risks.py)
- [Original source and publication limitations](docs/source-inventory.md)

## Skills demonstrated

Asset-based risk assessment, business impact analysis, relative likelihood estimation, transparent scoring, risk prioritization, technical communication and planning of security controls and acceptance tests.

## Scope and limitations

This is an academic scenario, not a risk assessment commissioned by a real organization. The input estimates are subjective and are not empirical breach probabilities or financial losses. The simplified model is useful for illustrating prioritization but does not capture uncertainty, existing control effectiveness, dependencies or residual risk. No live vulnerability scan, control implementation, incident response or residual-risk measurement is claimed. The public adaptation preserves the original memo's scores and ranking and excludes recipient information.

## Languages, tools and evidence status

**Languages and file formats:** Python, CSV, SVG, Markdown.

Original two-page memo scores and rank are reproduced in CSV and matrix. The exact published Python utility and CSV were run locally during review; output 63, 45, 32, 6 matched the four original priorities. No real-world control implementation or measured risk reduction is claimed.
