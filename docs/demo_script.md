# Live Demo Script — Pre-Sales Walkthrough

A ~15-minute script for demoing `roi_calculator.py` (and, if time allows,
the `project-1-dataops-anomaly-poc` dashboard as the underlying technical
proof) to a prospect or an interviewer. Each step pairs a screen action with
a business-value statement — the core pre-sales skill of translating a
feature into "why this matters to you."

## 1. Open with their pain, not your product (1 min)

> "Before I show you anything, let me play back what I heard in discovery:
> your team is spending about [X hours/month] manually reviewing
> transactions, and about [Y%] of those slip through with errors that cost
> you rework later. Does that still sound right?"

Wait for confirmation or correction — this is where credibility is built.

## 2. Show the technical proof, briefly (3–4 min)

Open `project-1-dataops-anomaly-poc` dashboard.

> "This is a working system — not a mockup — that ingests transaction data,
> enforces the governance rules your compliance team would require, and uses
> machine learning to flag the anomalies that rule-based checks alone would
> miss. Here's a live run against sample data..."

Point at: governance violations caught automatically, flagged anomalies
table, cohort segmentation. Keep this section tight — the goal is
credibility, not a code walkthrough, unless the audience is technical.

## 3. Transition to the business case (1 min)

> "So that's the 'can it work' proof. Now let's put your numbers into it and
> see what it's actually worth."

## 4. Walk through the ROI calculator live (5–6 min)

Open `roi_calculator.py`. Enter the prospect's own discovery numbers into
the sidebar inputs, live, in front of them.

> "You told me roughly [15,000 items/month], [3 FTEs], at about
> [$45/hour fully loaded], with a [4%] error rate. Let's plug that in..."

Let the metrics update live. Narrate each number:

- **Hours saved/month** — "This is time your team gets back for higher-value work, not just fewer keystrokes."
- **Payback period** — "This is the number your CFO is going to ask about first."
- **3-Year ROI** — "This is the number that justifies the budget conversation."

## 5. Handle the obvious objection before they ask it (2 min)

> "Two things people usually push back on here: first, the efficiency-gain
> assumption — that's a slider, and it's conservative by design; we'd
> validate the real number with your data in a paid pilot before you commit
> to anything full-scale. Second, this doesn't replace your team — it moves
> them from full-portfolio manual review to reviewing only what's flagged."

## 6. Close with a specific next step (1 min)

> "The next step I'd propose is a 2-week pilot using a sample of your own
> anonymized data, so these numbers stop being projections and become
> validated against your actual environment. Does [date] work to kick that off?"

---

**Tip for interviews:** if asked "how would you know this pitch is
resonating," the honest answer is: watch whether they start correcting your
numbers instead of just nodding — that's when they've mentally taken
ownership of the business case.
