# Open Stanley

[![Open Stanley](docs/social-preview.png)](https://harmix.github.io/open-stanley/)

[![version](https://img.shields.io/badge/version-0.21.1-blue)](open-stanley/CHANGELOG.md) [![license](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![tests](https://img.shields.io/badge/tests-passing-brightgreen)](open-stanley/tests) [![works in](https://img.shields.io/badge/works%20in-Claude%20Cowork%20%C2%B7%20Claude%20Code%20%C2%B7%20any%20SKILL.md%20agent-6f42c1)](#install)

An open head of content for the agent you already pay for. A free, open-source alternative to Stanley (getstanley.ai), Taplio, Supergrow and the other "AI head of content" subscriptions: a Claude plugin that writes LinkedIn and X posts from your own meetings, Slack, email and notes, in your voice, with a receipt for every claim.

It mines your own meetings, Slack, email, docs, and notes through whatever MCPs you have connected, drafts LinkedIn and X posts by editing your material into your voice (never by generating a claim from a topic), audits every draft against the 2026 AI-slop and platform rules, publishes and comments through your own browser, runs the daily rituals as scheduled tasks with a run log, and learns from every edit you make.

It is the loop that "AI head of content" products sell for $29–149 a month, rebuilt as a plugin, with the things they still don't do: read anything your agent can reach (your MCPs, but also your browser, so LinkedIn's own analytics and pages that block bots, and the files and apps on your computer) instead of a fixed list of integrations; keep your material in a folder you own; turn your corrections into rules you can read; prove where every claim came from; and run experiments on your own numbers. (Since autumn 2026 the paid tools have MCP servers too, so "works from Claude" is no longer the difference; `docs/compare.md` says what is.)

## Install

```
# Cowork: Plugins → Add → Add marketplace → Harmix/open-stanley, then install Open Stanley
# Claude Code:
/plugin marketplace add Harmix/open-stanley
/plugin install open-stanley@open-stanley

# Codex, or any agent that reads SKILL.md (Agent Skills standard)
npx skills add Harmix/open-stanley
```

Before you start, connect what holds your week, because mining finds stories only where it can read: your meeting notetaker (Pam Memory & Notetaker, Fathom, Granola or Fireflies), your team chat (Slack, Teams, Discord), Gmail and Google Drive or Notion. If ChatGPT is your main assistant, export your ChatGPT history and ask Claude to fill its memory from it. Setup counts your sources and tells you when there are too few.

Then say: **"set up Stanley"**. It works out what it can from Claude's memory, your connected sources, your profiles and your machine (platforms, formats, languages, audience, how much your laptop can run) and asks you to correct one short proposal instead of a list of questions. Then it reads your last 40–60 posts through your browser, tells you your median engagement and why your top three posts worked, offers two or three strategies that fit (from creators who do it well, labelled tested or untested), proposes three lanes, builds a voice from your own words plus the changes the evidence supports, each tested as an experiment on your own posts, schedules the runs for your machine, and checks the whole setup before it says done.

**New in 0.20: your year as one card.** After install, ask Claude "make my 2026 Wrapped". It reads your LinkedIn analytics for the year, finds your top posts, and gives you a card plus a draft post. No plugin? [Make it from the LinkedIn export](https://harmix.github.io/open-stanley/wrapped.html).

**What it adds to what you publish:** only two things ever carry the plugin's name, and both are images you choose to post: the LinkedIn Wrapped card (a small "Open Stanley" and its link at the bottom) and the opt-in weekly numbers card ("made with Open Stanley" on its source line). Posts, comments and messages never mention the plugin unless you write that yourself.

## Open Stanley vs the paid tools

| | Stanley (getstanley.ai) | Taplio / Supergrow / AuthoredUp | Open Stanley |
|---|---|---|---|
| Price | $44.99–149/month | $29–199/month | $0 on top of the Claude plan you have |
| Sources it reads | your past posts, voice notes | your past posts, trending posts | anything you have connected: meetings, Slack, email, calendar, docs, memory, plus voice notes |
| Where your material lives | their servers | their servers | a folder on your machine (`stanley-vault`) |
| Receipts for claims | no | no | every number and name maps to a story file with its source; a fact-checker agent recomputes |
| Learns from your edits | "learns your voice" | templates | stores every draft→final diff, promotes a rule after two repeats, retires rules you override |
| Experiments | no | no | tags each post with an arm (ending, hook) and reports lifts from your own ledger |
| Audit for AI tells | no | "AI detector" | a linter for the 2026 demotion signals, plus a `landing:` scorecard |
| Posting | their integration | their integration | your own logged-in browser (or any posting MCP you have) |
| Runs | their cloud | their cloud | scheduled tasks on your laptop, or Claude's cloud, your choice |

The full comparison, with what the paid tools do better, is in [docs/compare.md](open-stanley/docs/compare.md); one page per tool on the site: [vs Stanley](https://harmix.github.io/open-stanley/compare/stanley-alternative.html), [vs Taplio](https://harmix.github.io/open-stanley/compare/taplio-alternative.html), [vs Supergrow](https://harmix.github.io/open-stanley/compare/supergrow-alternative.html).

## Questions people ask

**Is there a free alternative to Stanley AI?** This. Same loop (ideas → drafts in your voice → schedule → numbers back), no subscription, your data stays on your machine.
**Does it work with Claude Cowork?** Yes, that is where it was built and where the first account runs it; also Claude Code and any agent that reads `SKILL.md`.
**Does it post for me?** It schedules and posts through your own logged-in browser after you say yes to the exact text; nothing goes out unapproved.
**Will the posts sound like AI?** Every draft starts from your words and goes through an audit for the patterns LinkedIn demotes (try it on any post, no install: [does this post sound like AI?](https://harmix.github.io/open-stanley/audit.html)); the first account went from a 1,150-impression median to a post with 85,934 impressions in its first week (November 2026), 91% of the account's 90-day reach from outside its network.
**Does it need a LinkedIn API key?** No. It reads and posts through the browser you are logged into.
**How much does it cost?** $0. It is MIT-licensed. You pay only for the Claude plan you already have (Pro or Max for Cowork and Claude Code).
**Which platforms?** LinkedIn and X first; Threads, Substack Notes, Bluesky, Mastodon, Reddit and Instagram or TikTok captions through the same logged-in browser. Short video ideas for Reels, TikTok and Shorts come from the `video` skill.
**What does it read?** Whatever your agent can reach: meeting notetakers (Pam, Fathom, Granola, Fireflies), Slack, Gmail, Calendar, Drive, Notion, GitHub, chats you name in Telegram or WhatsApp Web, and voice notes. Setup tells you if there are too few sources to find good stories.
**Who is it for?** Founders, operators and researchers who have real work to talk about but no time or ideas to post consistently. It is not a team approval tool (Supergrow is better there) and not a viral-post feed (Taplio is).

## Newsletter, tips, teardowns

One email a month with what the plugin posted, what the numbers said, and the tactics users sent in that we verified; [subscribe on Substack](https://openstanley.substack.com/subscribe). Have a tactic that worked for you? [Submit a strategy tip](https://github.com/Harmix/open-stanley/issues/new?template=strategy-tip.yml) with your numbers; verified tips go into the plugin and the newsletter, credited. Weekly [creator teardowns](https://harmix.github.io/open-stanley/creators/) study who is winning in a vertical, shapes only.

## Repo layout

The repo is a one-plugin marketplace: `.claude-plugin/marketplace.json` at the root points at `open-stanley/`, which is the plugin (paths in this README are relative to it).

```
open-stanley/.claude-plugin/   plugin manifest
skills/           17 skills; stanley/scripts/ holds the 7 CLI scripts, stanley/references/ the shared rules
agents/           critic, fact-checker, scout subagents
templates/        scheduled-task prompts (laptop and cloud preambles) and the launchd drain job
vault-template/   the empty vault a new user starts from
tests/            unit tests + tests/evals (audit fixtures, behavioral evals)
docs/             HOW-IT-WORKS, DESIGN, RESEARCH, CONTRIBUTING, research notes
```

## What it does

| You say | It does |
|---|---|
| "anything worth posting from this week's meetings?" | `mine`: pulls your meetings, Slack, sent mail, docs via your MCPs → story files with receipts |
| "write it" | `write`: edits the story into a post in your voice, audits it, hands it over with one question |
| "does this sound like AI?" | `audit`: the linter (`skills/stanley/scripts/stanley-audit`) plus an editor's read: claims, freshness, novelty |
| "find posts to comment on" | `scout`: your feeds through your browser, hard filters (not yours, not shown before, not stale), 1–3 sentence comments |
| "what should I film this week", "make a reel from this" | `video`: ideas from your real stories for Reels, TikTok and Shorts, each with a reference video that already works on the platform, a shot list you can film on a phone, your lines in your voice, captions; cuts and captions your footage with HyperFrames when installed. No generated faces or voices |
| "map the market", "rank the top N", a post with no story of my own this week | `atlas`: a post from public data in your vertical, rendered with `stanley-chart` (a sector-coloured treemap with real logos, no image model), every number checked with `stanley-trace`, four details from the sources, and "what should I map next"; the lane a new account can post in from day one |
| "write an article / a teardown" | `longform`: one long piece a month from the vault's receipts, cut down into the posts that point at it |
| "post it to both" | `publish`: LinkedIn + X through your browser (threads, first-comment links, scheduling), ledger updated |
| "how did it do?" | `recap`: deltas, who showed up, one recommendation |
| morning question, Sunday drafts, repackage, orbit, strategy check-in | `rituals`, as scheduled tasks from `templates/scheduled-tasks/` |
| "learn from what I actually posted" | `learn`: diff → rule after three recurrences; opt-in, text-free community contribution |

## The rules it runs on

1. Human-origin material first; no post from a topic.
2. Edit, don't generate; your own posts are the few-shot set.
3. No receipt, no claim.
4. Never re-say (your posts, your comment targets, your own posts as targets).
5. Audit before you see it.
6. Your edit is the training signal, and a file changes.

`skills/stanley/references/why-these-rules.md` has the failure log they come from.

## What about a "humanizer"?

There isn't one, on purpose. And there is a watermark to think about: since 2 August 2026 every word Claude generates carries Anthropic's SynthID-Text watermark, in the API, Claude Code and Cowork, no opt-out. Anthropic's own wording: light edits probably won't remove it, a complete rewrite will, and when Claude only proofreads a person's text there's very little for the watermark to attach to. That is the same conclusion the detector research reaches from the other side, so the plugin's answer is the same: keep as many words as possible yours. Commercial humanizers are themselves models with a detectable style (Pangram ships a classifier for them), and they make text worse for readers. The protection here is structural: the claim comes from you, the draft is an edit of your material with your own posts as the few-shot set, `stanley-audit` blocks the measured tells (vocabulary, "not X but Y", staccato lines, em-dash density, bold lists, bait closers, hashtags), a critic agent reads as your audience, and you make the last pass, which is recorded as training data. If you have detector API keys, `audit` reports their scores as information; it never rewrites to game them. When you want none of the text to be model-written, `humanpass` inverts the pipeline: Claude writes a structured brief (claim, facts with sources, forbidden terms, length, ending, a one-screen style guide), a human writes the post (you, a retained editor, or a writer hired by API at ~$1.50–2 on Prolific, cents on Microworkers, $6–9 on Textbroker), and `stanley-brief verify` checks facts, terms, length, and that the result is a real rewrite (3-gram overlap with any model draft under 25%).

## Recommended MCPs

The plugin works with whatever you have connected and suggests, once, one server per gap from `skills/stanley/references/recommended-mcps.md`: Buffer or Typefully for posting, the official X MCP for X search and analytics, Pam Memory & Notetaker for meetings and memory in one server (built by the author's company, so read that as a maintainer's pick; Fathom/Granola/Fireflies work the same for transcripts), Exa for fact-checking (no key needed), Replicate or Recraft for images, Canva for carousels, Deepgram for voice notes, Slack for approvals, GPTZero or Pangram for detection scores, Prolific for the paid human lane. The plugin declares no servers; it names them and you connect what you want. No LinkedIn scrapers, ever.

## How it learns, and how it experiments

- **Your voice**: `voice.md` holds 15–40 of your real posts and comments verbatim, plus a yaml block the linter reads. Every draft→final diff is stored; a pattern that recurs three times is proposed as one rule, and on your yes it becomes a file change.
- **Creators you admire**: `study` reads a creator's feed through your browser and extracts *shapes* (openers, bodies, endings, specificity moves), never sentences, into `shapes/`. A catalog for Paul Graham, Dharmesh Shah, Yamini Rangan, Yuriy Zaremba, and Vitalii Dodonov (Sept 2026) ships in `skills/study/references/`.
- **Your audience**: `stanley-stats` computes medians and lifts by lane, shape and hook feature from the ledger, and runs the experiments you declare in `strategy.md` (`experiment: number-in-hook | variants: with, without | metric: engagement | min_n: 4`). Posts alternate variants; the weekly recap reports arms and refuses to call a result under the minimum sample. Resolved bets are written into `strategy.md` with numbers and dates.

## Visuals

`stanley-preview` renders any draft as a LinkedIn or X card with the "…more" fold marked and per-tweet counts (this is the "Edit this draft" image the paid product sends, with the fold added). `visuals` also covers charts from your own numbers, PDF carousels for LinkedIn documents, source screenshots, and image-generation MCPs if you have one connected. No stock imagery, no generated illustrations by default.

## Why it works in 2026

LinkedIn silently demotes "generic AI" posts (May 2026) and a million people have clicked "seems like AI slop" (Aug 2026). Detectors measure post-training style, not authorship: text that starts as your words and is edited by a model reads human to both readers and classifiers; text generated from a prompt and then "humanized" does not. The biggest AI builders on LinkedIn now write "no AI was used" on their posts. Open Stanley is built for that environment: it only ever edits what you gave it, and it shows you the receipt. The research behind this is in `docs/research/` and `docs/RESEARCH.md`.

## Vault

Your state is a folder of markdown and jsonl (`vault-template/`): who you are, your strategy, your voice with verbatim exemplars, standing instructions, stories with sources, a ledger of every post/comment/run/surfaced link, and your draft→final diffs. Keep it in a plain folder inside your synced Google Drive (laptop mode) or mirror it through the Drive/Notion MCP (cloud mode); git is an option for Claude Code and CI.

## Scheduled tasks: laptop or cloud

The rituals (`templates/scheduled-tasks/`) run as Cowork scheduled tasks or Claude Code routines. Every run records what it promised and what it delivered; a run that finds nothing still reports.

Two modes. **Laptop mode (default):** the vault is a plain folder inside your desktop-synced Google Drive (or iCloud/Dropbox), every scheduled task runs on your computer with that folder and your browser, so each job reads LinkedIn and X itself; runs happen only while the computer is awake, and a run the computer missed is caught up by the next run or on "catch up" (`stanley-vault missed`). **Cloud mode:** tasks run in the cloud with your connectors and no browser; the vault is mirrored through the Google Drive (or Notion) MCP and browser-only work waits in a queue for the `drain` task on your laptop. Git is for Claude Code users running jobs from their own machine; Cowork scheduled tasks can't clone a private repo. Details and costs: `skills/stanley/references/vault-backends.md` and `scheduling.md`. Your own rule overrides live in the vault's `skills/` folder and load in every run, local or cloud. The plugin is the same on Cowork and Claude Code; Claude Code inherits your claude.ai connectors when you're logged in with the subscription.

## Tests, versioning, CI

`make test` (inside `open-stanley/`) runs the deterministic audit fixtures and the unit tests (`tests/`, 68 at 0.21.1: audit rules, vault ledger, stats and experiments, preview rendering, plugin structure and version consistency, public claims). `.github/workflows/ci.yml` runs them on every push. Versions are semver in `.claude-plugin/plugin.json`, mirrored in `marketplace.json` and `CHANGELOG.md`; a test fails if they disagree. Behavioral evals for the skills live in `tests/evals/evals.json` and run through Anthropic's skill-creator (blind A/B against the previous version).

## Related open-source projects

- [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills): Claude Code and Codex skills for LinkedIn posts, comments and replies, with a post audit. Good if you want single skills you call by hand.
- [liftli-ai/linkedin-agent-skills](https://github.com/liftli-ai/linkedin-agent-skills): A set of skills for Claude Code, Codex, Cursor and Gemini CLI: hooks, comments, a profile audit and a pre-post check.
- [JayantChopra/stanley-mcp-playground](https://github.com/JayantChopra/stanley-mcp-playground): recipes for driving the paid Stanley from Claude over its MCP.

Open Stanley is the loop around skills like these: it mines your own sources, keeps a vault, runs on a schedule and learns from your edits.

## Contributing

Rules are measurable. `tests/evals/run_audit_tests.py` runs the deterministic tests; `tests/evals/evals.json` holds the behavioral evals for skill-creator. A rule PR needs a fixture that proves it. See `open-stanley/docs/CONTRIBUTING.md`; coding agents read `AGENTS.md`. Every public number and promise is listed in `open-stanley/docs/claims.yml` and checked by CI, so the README, the website and the plugin cannot drift apart. Security: `SECURITY.md`, audit in `open-stanley/docs/SECURITY-AUDIT.md`. If you opt in inside the plugin, it will prepare a monthly, text-free contribution of which rules fired and which edits you made (schema in `skills/learn/references/contribution-schema.md`). MIT.

