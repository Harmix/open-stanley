---
name: humanpass
description: Get a post written by a human (the user themselves by default, a retained editor, or a paid writer hired through an API such as Prolific, Microworkers, Textbroker, human-mcp.io or Upwork MCP) from a structured brief instead of from model prose, so the words really are a person's. Use when the user asks for a human writer, "hire someone to write this", a second pair of eyes, or when strategy.md marks a lane as human-written.
---

# Human pass

Some posts should be written by a person: the user wants the words to be theirs, or wants a writer's ear on something that matters. A human polishing Claude's draft does not give them that; the sentences are still the model's. So the order is reversed: **Claude produces a brief, a human writes, Claude checks the facts.** The writer never sees model prose.

This is not a way to hide that AI was used. If the user asks for text that passes an AI check, say the plugin does not do that, and offer to help them write it themselves. If a publication, school or client has a rule about AI help, follow it and say what was used.

## 1. Who writes

| Tier | Who | Cost | Latency | When |
|---|---|---|---|---|
| 0 (default) | **The user**, from a voice note or three typed lines, with Claude only structuring | free | minutes | Every post, if they'll do it. Their words, their best voice |
| 1 | **A retained editor** reached through the user's `notify` channel (Slack/Telegram/email), briefed once with the style guide | $50–500/post, or a monthly retainer | hours | Users who already have one |
| 2 | **Prolific (AI Task Builder)** via REST/CLI: native-English filter, style guide as `rich_text` blocks, ~8-minute task | ~$1.50–2.20 per 250 words all-in ($8/hr floor + ~40% fee) | minutes–hours | The default paid lane: scriptable end to end, vetted pool |
| 3 | **Microworkers API 2.0**: set your own price, country-filter to US/UK/CA, pay only on "satisfied" | $0.30–1.00 per task (+7.5–10% fee, $10 deposit) | minutes–hours | The cents lane; expect variance, use for volume or A/B against tier 2 |
| 4 | **Textbroker TeamOrder** (SOAP API): a standing hand-picked writer group that learns the voice | ~$6–9 per 250 words at 3–4★ | hours–days | Posts that matter, once you've found writers who nail it |
| 5 | **human-mcp.io** (19 MCP tools, escrow, `post_task`/`request_revision`/`approve_and_pay`, $1 min) or **Upwork MCP** (official, OAuth; a human must confirm hires and pay on upwork.com) | $1.15+ / freelancer rate | unverified / hours–days | Agent-native experiments; liquidity unproven, say so to the user |

Not usable: Amazon MTurk (closes 30 Sep 2026), Fiverr (no ordering API), RentAHuman (physical tasks only), Rev (transcription only), "Hire Human" (hirehuman.ai is a job-training program, not a marketplace). Full research with prices and links: the parent repo's `docs/research/human-rewrite-and-mcps.md`.

## 2. The brief, never the draft

`skills/stanley/scripts/stanley-brief make stories/<slug>.md --claim "<the user's one sentence>" --vault <vault> --platform linkedin --length 180 > drafts/<slug>.brief.json`

The brief carries: the claim, the material (quoted story text with its source), the facts to keep exactly, required and forbidden terms, length band, ending style, and a short negative style guide from `voice.md` (what this person never does), plus 3–5 of the user's own posts as exemplars when the writer is human (add them by hand from `voice.md`; keep the guide under one screen, long guides get skimmed at these prices). Sensitivity: if the story is `anonymize`, strip names and exact figures before the brief leaves the machine; if `private`, no external writer at all.

If a Claude draft already exists, do not send it. Keep it only to run the overlap check in verification.

## 3. Placing the task

- Tier 0: the Soapbox question, or "give me three lines on this and I'll shape them"; then Claude proofreads *their* text lightly and changes nothing else.
- Tier 1: send the brief through `notify`; wait for the reply in the same channel; no chasing more than once a day.
- Tier 2/3: create the task from the brief through the platform API (the platform is configured by the user in `my-human.md` under `humanpass:` with tier, API key location, budget per post, and country filter). Poll for completion; never auto-approve on receipt. Money: before creating any paid task, show the user the platform, the price and the cap and get a yes for that one task; the cap is $25 per post unless the user sets a lower one in `my-human.md`; never create a task or approve a payment under a standing setting.
- Never use tier 2–5 for a `private` story, and never include the user's handles or company name unless `sensitivity: ok`.

## 4. Verify before it goes anywhere

`skills/stanley/scripts/stanley-brief verify drafts/<slug>.brief.json <returned.txt> --draft drafts/<slug>.md`

- FAIL on: forbidden terms, hashtags, length outside band, wrong ending style, or **3-gram overlap above 25% with a model draft** (that means the writer edited instead of writing; request a revision, don't pay for it).
- CHECK on: a fact not found verbatim (ask the writer or the user; a dropped number may be deliberate).
- Then the normal path: `stanley-audit`, preview, the user's own final read. If the user edits the human text, store the diff; it's still voice data.

## 5. Pay and record

Approve and pay on the platform only after verification passes and the user says yes to that payment; rate honestly (ratings are the platform's quality control). Record the cost and tier in the ledger entry (`post-add --lane … --shape …` plus `humanpass: {tier, cost}` if the user wants spend tracked) so `stanley-stats` can compare human-written vs. self-written posts on the same metric. That comparison is the only way to know whether the paid lane is worth it for this audience.
