# Pre-Sales Business Case & ROI Toolkit

A solution-consulting / pre-sales engagement toolkit: discovery questionnaire → project charter → interactive ROI calculator → business case one-pager → RAID log. It models the full pre-sales technical workflow end to end, from initial discovery through to a quantified business case.

It pairs with **`project-1-dataops-anomaly-poc`**: that repo is the technical proof that the underlying solution works; this one is the business layer — quantifying value and running the engagement around it.

## What's in here

| File | Purpose |
|---|---|
| `docs/discovery_questionnaire.md` | Structured questions for a discovery call — the input to everything else |
| `docs/project_charter.md` | Pilot engagement scope, timeline (Gantt), success criteria, stakeholders |
| `roi_calculator.py` | Live, interactive Streamlit ROI calculator |
| `docs/business_case_one_pager.md` | Worked example + template of a business case document for an economic buyer |
| `docs/raid_log.md` | Risks/Assumptions/Issues/Dependencies log for the pilot |
| `docs/demo_script.md` | Walkthrough script pairing each screen with a business-value statement |

## Run the ROI calculator

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run roi_calculator.py
```

Open the local URL Streamlit prints. Adjust the sidebar inputs to see hours saved, monthly/annual savings, payback period, and 3-year ROI update live.
