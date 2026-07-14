# Project Charter — Pilot Engagement

**Engagement:** Automated Transaction Governance & Anomaly Detection Pilot
**Sponsor:** VP of Operations (prospect side)
**Engagement Lead:** Solutions Engineer / Project Engineer (you)

## Objective

Prove, using the prospect's own (anonymized) data, that automated governance
validation + ML-based anomaly detection can cut manual review effort by
≥60% and reduce time-to-report from days to same-day — within an 8-week
paid pilot.

## Scope

**In scope:** transaction data ingestion, governance rule configuration,
anomaly model tuning, dashboard rollout, parallel-run validation against the
existing manual process.

**Out of scope:** source-system integration/migration, non-transaction data
domains, permanent production hosting (pilot runs on a sandboxed environment).

## Milestones

```mermaid
gantt
    title Pilot Engagement Timeline
    dateFormat  YYYY-MM-DD
    section Discovery
    Discovery & data sample audit     :a1, 2026-08-03, 10d
    section Build
    Pipeline + governance rules       :a2, after a1, 15d
    Anomaly model tuning + dashboard  :a3, after a2, 7d
    section Validation
    Parallel run vs. manual process   :a4, after a3, 10d
    Pilot readout & business case     :a5, after a4, 5d
```

## Success Criteria

- ≥60% reduction in manual review hours during parallel run
- Governance layer catches 100% of structural rule violations in sample data
- Anomaly model precision validated against prospect's known historical incidents
- Signed-off business case one-pager delivered to economic buyer by Week 8

## Stakeholders

| Role | Responsibility |
|---|---|
| VP of Operations (Sponsor) | Final go/no-go decision |
| Ops Team Lead | Day-to-day pilot data access, feedback on flagged anomalies |
| IT/Security Lead | Data access approval, environment scoping |
| Solutions/Project Engineer | Build, tune, and present pilot results |
| Account Executive | Commercial terms, stakeholder alignment |
