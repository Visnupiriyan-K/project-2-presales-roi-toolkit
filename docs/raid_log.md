# RAID Log — Sample Pre-Sales / POC Engagement

Risks, Assumptions, Issues, Dependencies tracked across a simulated pilot
engagement (pairs with `project_charter.md`). This is the kind of artifact
a project engineer/consultant owns and updates weekly during delivery.

## Risks

| ID | Description | Likelihood | Impact | Owner | Mitigation |
|---|---|---|---|---|---|
| R1 | Prospect's data quality is worse than discovery sample suggested | Medium | High | Solutions Engineer | Run governance validation first; report breach rate before modeling |
| R2 | Anomaly model produces too many false positives during pilot | Medium | Medium | Solutions Engineer | Tune contamination threshold iteratively during parallel run |
| R3 | Key stakeholder unavailable for pilot sign-off | Low | High | Account Exec | Confirm stakeholder availability during discovery, not after kickoff |
| R4 | IT/security review delays data access | Medium | High | Project Engineer | Start security questionnaire in week 1, not week 4 |

## Assumptions

| ID | Description | Owner |
|---|---|---|
| A1 | Prospect can provide a representative 3-month data sample | Prospect |
| A2 | Current manual error rate (self-reported in discovery) is materially accurate | Prospect |
| A3 | No major source-system migration planned during the pilot window | Prospect |

## Issues

| ID | Description | Status | Owner | Resolution |
|---|---|---|---|---|
| I1 | Sample data delivered missing lender_id on ~15% of records | Resolved | Solutions Engineer | Governance layer flagged and reported back to prospect's data team |
| I2 | Dashboard access request stuck in prospect's IT ticketing queue | Open | Project Engineer | Escalated via Account Exec to sponsor |

## Dependencies

| ID | Description | Depends On | Target Date |
|---|---|---|---|
| D1 | Pipeline build | Sample data delivery | Week 2 |
| D2 | Dashboard rollout | Governance rules signed off by prospect's compliance team | Week 5 |
| D3 | Pilot success readout | 2 full weeks of parallel run data | Week 8 |
