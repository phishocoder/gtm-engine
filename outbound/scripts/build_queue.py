#!/usr/bin/env python3
"""Build a daily outbound queue + draft emails.

- Reads leads from outbound/leads/leads.csv
- Selects up to N leads not yet contacted
- Writes:
  - outbound/queue/YYYY-MM-DD/queue.csv
  - outbound/queue/YYYY-MM-DD/drafts/<lead-id>.txt

No sending occurs.
"""

import csv
import os
from datetime import date

DAILY_LIMIT = int(os.environ.get("DAILY_LIMIT", "10"))
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
LEADS_CSV = os.path.join(BASE_DIR, "leads", "leads.csv")
OUT_DIR = os.path.join(BASE_DIR, "queue", str(date.today()))
DRAFTS_DIR = os.path.join(OUT_DIR, "drafts")

TEMPLATE = """Subject: Quick question about your intake

Hi {first_name} — quick question.

If I could map your intake/workflow end-to-end and identify the top 3 places time leaks (and how to fix them), would that be useful right now?

I’m doing a **$199 Ops Clarity Pack** this week:
- 1-page workflow map
- top 3 fixes ranked
- 24-hour turnaround

If you want, reply with which workflow is most annoying (leads → booked calls, onboarding, invoicing, etc.).

— Phil
https://calendly.com/philshobo
"""


def ensure_dirs():
    os.makedirs(DRAFTS_DIR, exist_ok=True)


def load_leads():
    leads = []
    with open(LEADS_CSV, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # skip blank lines
            if not row.get("email"):
                continue
            leads.append(row)
    return leads


def select_leads(leads):
    # v1: naive selection = first N rows
    return leads[:DAILY_LIMIT]


def write_queue(selected):
    queue_path = os.path.join(OUT_DIR, "queue.csv")
    with open(queue_path, "w", newline="", encoding="utf-8") as f:
        fieldnames = ["company", "first_name", "last_name", "email", "role", "website", "workflow_notes", "source"]
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in selected:
            w.writerow({k: row.get(k, "") for k in fieldnames})


def write_drafts(selected):
    for i, row in enumerate(selected, start=1):
        first = row.get("first_name") or "there"
        txt = TEMPLATE.format(first_name=first)
        fname = f"{i:02d}_{(row.get('company') or 'lead').strip().replace(' ', '_')}.txt"
        path = os.path.join(DRAFTS_DIR, fname)
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)


def main():
    ensure_dirs()
    leads = load_leads()
    selected = select_leads(leads)
    write_queue(selected)
    write_drafts(selected)
    print(f"Built {len(selected)} drafts in {OUT_DIR}")


if __name__ == "__main__":
    main()
