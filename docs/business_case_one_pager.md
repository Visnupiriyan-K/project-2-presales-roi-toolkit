# Business Case One-Pager (Template + Worked Example)

This is the leave-behind document after a discovery call and demo — one page,
quantified, and written for an economic buyer who wasn't in the room.

---

## Worked Example: Mid-Size Lending Operations Team

**Problem statement**
The client's operations team manually reviews and reconciles ~15,000
transactions/month across 3 FTEs, at a 4% manual error rate that regularly
triggers rework and delayed monthly reporting to leadership and external
stakeholders (investors, auditors).

**Proposed solution**
An automated data pipeline that ingests transaction feeds, applies governance
validation rules, and flags statistical anomalies via machine learning —
replacing full-portfolio manual review with exception-based review (see
`project-1-dataops-anomaly-poc` for the working technical reference).

**Quantified business impact** *(generated from `roi_calculator.py` using these inputs)*

| Metric | Value |
|---|---|
| Manual hours/month today | 1,000 hrs |
| Hours saved/month (70% efficiency gain) | 700 hrs |
| Monthly savings (labor + error reduction) | ~$94,500 |
| Annual savings | ~$1.13M |
| Implementation + Year 1 software cost | $85,000 |
| Payback period | < 1 month |
| 3-Year ROI | ~1,560% |

**Implementation approach**

1. Weeks 1–2: Discovery + data source mapping
2. Weeks 3–5: Pipeline build + governance rule configuration
3. Week 6: Anomaly model tuning + dashboard rollout
4. Week 7: Parallel run alongside existing manual process
5. Week 8: Cutover + hypercare

**Risks & mitigations**

- *Data quality unknowns* → discovery includes a sample-data audit before build starts.
- *Team adoption* → dashboard designed around existing review workflow, not a new tool to relearn from scratch.
- *Model false positives early on* → contamination threshold tuned during parallel run before full cutover.

**Call to action**
Approve a 2-week paid pilot using a sample of the client's own (anonymized)
data to validate the projected 70% efficiency gain before committing to full
implementation.

---

## Template (blank)

**Problem statement:**
**Proposed solution:**
**Quantified business impact:** (pull directly from `roi_calculator.py`)
**Implementation approach:**
**Risks & mitigations:**
**Call to action:**
