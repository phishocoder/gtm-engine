# GTM Engine (Phil Shobo)

Purpose: a lightweight outbound system that produces **high-quality email drafts** nightly (no auto-send), tracks follow-ups, and helps you get to your **first paying consulting clients**.

## Guardrails
- **No automated sending**. This repo generates drafts + a send queue.
- Start volume: **10/day**.
- Offer: **$199 Ops Clarity Pack** (a/k/a clarity pack / diagnostic).

## Quick start
1) Add leads to `outbound/leads/leads.csv` (or drop a new CSV in the same folder).
2) Run: `python3 outbound/scripts/build_queue.py` (creates today’s send queue + drafts).
3) Review drafts in `outbound/queue/YYYY-MM-DD/` and copy/paste into Gmail as Drafts.

## Configuration
Edit `outbound/docs/config.md`.

---

## Current assumptions
- Sending identity: **phil@ghostsop.com** (via Gmail forwarding)
- Niche: *broad initially* (we’ll narrow to the first segment that converts)

## Status
MVP scaffold.
