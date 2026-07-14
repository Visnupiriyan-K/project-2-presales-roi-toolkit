# Pre-Sales Business Case & ROI Toolkit

A simulated solution-consulting / pre-sales engagement: discovery
questionnaire → project charter → live ROI calculator demo → business case
one-pager → RAID log. This project demonstrates the full pre-sales technical
motion, not just a piece of code — the artifacts an interviewer for a
Solutions Engineer, Pre-Sales Consultant, or Project Engineer role will
actually ask you to walk through.

It's designed to be demoed alongside **`project-1-dataops-anomaly-poc`**:
that repo is the "can it work" technical proof; this one is the "what's it
worth, and how do we sell/deliver it" business layer.

## What's in here

| File | Purpose |
|---|---|
| `docs/discovery_questionnaire.md` | Structured questions for a discovery call — the input to everything else |
| `docs/project_charter.md` | Pilot engagement scope, timeline (Gantt), success criteria, stakeholders |
| `roi_calculator.py` | Live, interactive Streamlit ROI calculator — the centerpiece demo |
| `docs/business_case_one_pager.md` | Worked example + blank template of the leave-behind document for an economic buyer |
| `docs/raid_log.md` | Risks/Assumptions/Issues/Dependencies log for the pilot |
| `docs/demo_script.md` | Word-for-word walkthrough script pairing each screen with a business-value statement |

## Run the ROI calculator

```bash
cd project-2-presales-roi-toolkit
python -m venv .venv && source .venv/bin/activate   # optional
pip install -r requirements.txt
streamlit run roi_calculator.py
```

Open the local URL Streamlit prints. Adjust the sidebar inputs to see hours
saved, monthly/annual savings, payback period, and 3-year ROI update live —
this is exactly what you'd do live in front of a prospect or interviewer.

## How to use this in an interview

1. Lead with `docs/discovery_questionnaire.md` — explain that a business
   case is only as good as the discovery behind it.
2. Open `roi_calculator.py` live and plug in a scenario (or the interviewer's
   own numbers, if they'll give you any) — follow `docs/demo_script.md`.
3. Show `docs/business_case_one_pager.md` as the artifact that goes to an
   economic buyer who wasn't in the demo.
4. If asked about delivery/project management skills specifically, pull up
   `docs/project_charter.md` and `docs/raid_log.md` — these show you can run
   the engagement after the sale, not just pitch it.

## Why this pairs well with the technical POC

Pre-sales/solutions-consulting roles get evaluated on two axes: can you
build credible technical proof, and can you translate that into a business
case a non-technical buyer will act on. Most candidates show one or the
other. This pair of repos is built to show both, using the same underlying
domain (automating manual transaction review) so the story is coherent
across both conversations.
