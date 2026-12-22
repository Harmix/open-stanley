# Changelog

All notable changes to this plugin. Versions follow semver: MAJOR for a change that breaks the vault format or a skill's contract, MINOR for a new skill/script/rule set, PATCH for rule tweaks and fixes. Users only receive updates when `version` in `.claude-plugin/plugin.json` is bumped; the marketplace entry and this file must carry the same number (enforced by `tests/test_plugin_structure.py`).

## 0.22.1 — 2026-12-22

The directory's security scan flagged permission settings in 0.22.0. It was right.

- Removed `templates/launchd/`: an optional background job that ran Claude with the browser, scripts and file writes pre-approved. The queue is worked at the start of a session or when you ask. If you installed that job, unload `com.open-stanley.drain` and delete its plist and script.
- The scheduling guide no longer recommends automatic approval. The permission setting is the user's choice, and a run that needs a yes waits for it.
- The scheduled-task prompts still allowed posting items "marked auto-approve in strategy.md"; 0.22.0 missed that. Gone: they post only text you said yes to.
- `drain` posts a queued comment or post only when the item records your yes to the exact text.

## 0.22.0 — 2026-12-22

Directory check on 0.21.1: three findings fixed. The browser-posting finding is open.

- No auto-post. The `autonomous: true` lane setting is gone; every post and comment needs a yes to the exact text, as the README says.
- No AI-checker features. The optional scores are removed, and `humanpass` is for getting a person to write, not for hiding that AI helped.
- No generated images. `visuals` and the suggested servers no longer include image models; cards and charts are rendered from the user's own text and numbers.
- README says what `image-clean` removes from images before an upload. It no longer runs on images made with AI.

## 0.21.1 — 2026-12-19

Directory check on 0.20.0, fixed except the browser-posting finding, which is appealed.

- The plugin names the servers it works well with and never gives an address or install command: `recommended.mcp.json` is gone, and the suggestions, the video skill and the docs point to each tool's own setup page.
- humanpass never spends under a standing setting: every paid task and every payment needs the user's yes for that one task, with a cap of $25 per post unless the user sets a lower one.
- README says what carries the plugin's name in what users publish (the Wrapped card and the opt-in weekly card), and nothing else.

## 0.21.0 — 2026-12-18

Checked against what Stanley, Taplio, Eden and Supergrow shipped this autumn; the parts that help a founder are here now, done the plugin's way.

- `stanley-vault calendar`: an HTML content calendar (week rows) of what went out with its impressions, what is scheduled, and the drafts that are ready with no slot. The Sunday run ends with it.
- `stanley-stats`: "by day and time posted" (read from LinkedIn and X post ids, so old posts count without tagging) and "posts that brought followers".
- `metrics-add --followers --profile-views --link-clicks`: the per-post numbers LinkedIn's post analytics shows; recap reads them at the 7-day pull.
- rituals: Interview (five to seven questions, one at a time, about the user's real week; the answers become stories and up to three drafts), Second wave (the evidence for plain reposts of old winners is weak here, so the default stays a new story in the winning shape), Calendar.
- recap: comment-keyword replies. When a post asks people to comment a word for a resource, recap lists who did and sends the user's message after a yes, at most 20 a day, each verified; `comment-add --kind dm`.

## 0.20.0 — 2026-12-17

Wrapped: your year on LinkedIn as one card you can post.

- recap (section 4d): "make my 2026 Wrapped" or "year in review" reads the 365-day LinkedIn analytics (impressions and the change vs. last year, reactions and comments, new followers, top five posts), adds a before/after line from the ledger when there is enough data, renders the card and drafts the post in the user's voice. Offered once in December recaps.
- `stanley-chart --kind wrapped`: the "LinkedIn Wrapped" card, made like Spotify Wrapped 2025: dark grain with a soft aurora, one accent colour, the type and its emoji, one giant number, one sentence that fits the type, the top three posts. A type picked from the numbers (The Breakout, The Late Bloomer, The Headliner, The Conversation Starter, The Bookmark, The Metronome, The Sniper, The Quiet Builder) sets the colours; the name moves the aurora, so no two cards look alike.
- stanley router: year-in-review requests go to recap.

## 0.19.5 — 2026-11-28

The directory check still read two lines as "uses a credential from the user's machine": the 0.19.4 changelog entry named a user config file, and the Deepgram sample still passed an API key through `env`.

- `recommended.mcp.json`: the Deepgram entry no longer sets any environment variable; the `dg` CLI asks for its own key when you set it up.
- Changelog wording no longer names a user config file.

## 0.19.4 — 2026-11-24

The directory's automatic check said the plugin "uses a credential from the user's machine". No real key was ever in the repo; three passages read that way and are changed.

- `recommended.mcp.json`: the Deepgram sample uses the placeholder `YOUR_DEEPGRAM_API_KEY` instead of a `user_config` value the manifest never declared.
- `stanley` operating rules: a key is added by the user where the server or tool asks for it; the plugin never reads a key, token or cookie from the user's machine, environment or config files.
- Research notes: no longer suggest opening the user's own config files to find connected servers (ask the user and check the tool names instead), and no git token for private marketplaces.

## 0.19.3 — 2026-11-10

What a recap took three rounds of corrections to learn, now the default for everyone.

- recap triages every incoming comment into reply, like only and ignore, and drafts only for the reply tier (a real question, a disagreement with substance, someone building something adjacent). When unsure, like only.
- "Already replied" and "already liked" are read from the thread's structure after a reload right before reporting (the user's nested "Author" reply, a filled thumb with a count), not from page text: people reply by hand between runs, and a second click on a liked thumb removes the like.
- Likes: `likes: ask` by default, `likes: auto` when the user turns it on; clicked from a screenshot and confirmed on screen. Never text without a yes.
- Reply drafts are shown under the commenter's full text (and the user's original comment), never as a summary, and never carry a commitment the user did not make.
- scout decides first whether the user agrees, disagrees or has nothing to add; with nothing to add it shows the target without a comment.

## 0.19.2 — 2026-11-09

From the first review of 0.19.0.

- onboard works things out before it asks: platforms, formats, languages, audience and goal from Claude's memory, connected sources and the profiles in the browser, the machine's RAM read on the device; then one proposal to correct ("I think this works for you, tell me what to change"), and a question only for what nothing can answer.
- Voice is a starting point, not the target: `voice.md` has **Keep** (their words and rhythm, from their posts) and **Change** (what the evidence says holds them back: their weaker posts, their audience, creators in their field and one outside it, the platform research), and each change is an open experiment on their own posts that the weekly tune promotes or drops. `write` and `video` apply it.
- No profile skill: the profile check is onboarding step 7 and the monthly check-in, written so a stranger understands it, clarity before voice.
- Modes, not new skills or tasks: `drafting: questions`, video in `formats` and `schedule: light` change what the same scheduled tasks do, switched with one sentence; the separate video task is gone.
- `onboard/references/strategies.md` now matches the landing page's list (your stories, atlas, observation, experiment, series, repackage, study, longform, yours), with "From teardowns" and "From users" sections that grow and are read first.

## 0.19.1 — 2026-11-09

Second public teardown: James Hawkins (PostHog), 45 LinkedIn posts, with a shapes-only entry in `creators-latest.md`. The study skill now decodes posting times from LinkedIn post ids (id >> 22 is milliseconds since 1970), which is how the teardown compares a creator's first and second post of the day.

## 0.19.0 — 2026-11-09

Setup that works without anyone explaining it, for people who do not post the way the first user does.

- onboard asks six things first (platforms, formats, languages, audience and goal, drafts or questions, the machine) and writes them where every run reads them; counts the connected sources and, at two or fewer, says plainly that mining will be thin and which two connectors to add first (notetaker, team chat), offers messenger chats through the logged-in browser and a ChatGPT history import into Claude's memory; offers two or three strategies from `references/strategies.md` (story first, data maps, habit then the tool, short essays, founder life on video, questions not drafts, industry field notes, memes), each labelled tested here, from a teardown, or untested; schedules a light set of runs for 8 GB laptops; team mode for co-founders; a setup check before it says done.
- `video` (new skill): weekly video ideas from mined stories for Reels, TikTok and Shorts, each with a reference video found on the platform, a shot list, spoken lines in the user's voice, on-screen text and a caption; cuts and captions the user's footage with HyperFrames when installed. No generated faces or voices. `templates/scheduled-tasks/video-weekly.md`.
- `profile` (new skill): reads each profile as a stranger would, checks it against the lanes, rewrites failing parts in the user's voice, asks AI assistants who the user is; changes only with a yes, verified live. Closes the one feature both open-source LinkedIn skill sets had that this plugin did not.
- mine: chats the user names in Telegram Web, WhatsApp Web or LinkedIn messages; coding-agent sessions; every story states the situation in two or three sentences and quotes the line with the sentences around it ("quotes pulled out of context" is why an early user stopped).
- write and weekly drafts follow `platforms:`, `languages:` (written in the language, never translated line by line) and `drafting: questions` (the story, the one question and two or three angles, no prose).
- publish: Reddit only where a subreddit's rules allow it, written for that community; Instagram and TikTok by web upload or recorded as manual.
- Tests: every skill is in the router table (`audit` was missing); onboarding asks and checks what it says. 65 tests.

## 0.18.0 — 2026-11-09

What one user's Sunday took eight rounds of prompts to get, so the next user gets it on the first run.

- `stanley-trace` (new script): every number in a post, the graphic's text and the first comment must trace to `data.csv` (a value, a total, the same value in the next unit) or to `claims.csv` (a URL and an exact quote containing the value, or a computed expression). Other currencies, percentages and ratios always need a claim. Tested on the real Toronto atlas post: it flags exactly the numbers that had no source.
- atlas: `references/data-check.md`, the routine that finally made a "Top N" right after four rounds by eye: a rulebook written before any checking (with the date rule asked of the user once), two coverage sweeps by different methods plus the biggest names searched by name, a claims ledger, a blind rebuild by a second agent, `stanley-trace` until PASS, one adversarial pass. Topic choice: the audience's own world (city, industry, peers) over a platform's share chart; a rejected atlas topic is replaced in the same run.
- `stanley-chart`: the default is now the style the user approved after rejecting three: portrait 1080x1350, paper background, a newspaper grotesk, one muted colour per `group` with a legend, white logos, a key for boxes too small to label, `status=target` drawn dashed, `--note` for the outlier left out, `--asof` bottom right, and `--unit '${}M'` prints $750M. No mono font, no dark dashboard, no rainbow.
- write and critic: the two-sentence test (is something surprising, funny or personal in the first two sentences?), because the user stopped reading two of three weekly drafts after two sentences; experiments told result first; never frame the author as smarter than the model or others; personal tool tricks are not posts for a general audience; links in the first comment; thank only people who are in the post.
- mine: a story about someone else's decision still in progress gets `status: hold` with `hold_until`; weekly drafts skip it and list it. rituals: a rejected draft is replaced in the same lane in the same run.

## 0.17.2 — 2026-11-09

- Nothing is reported as posted until it is seen live. A scout run told the user a comment was posted when the text was still in LinkedIn's comment box: its check searched the page text, which includes the box. `references/verify-live.md` reloads the post and looks for the text outside every editor, under the user's name (tested on a saved comment and on unsent text). `comment-add` refuses a posted comment without `--verified "<what you saw>"`, and `post-add --via publish` refuses without it; scout, drain, publish and the stanley rules say to check first.
- Browser runs close the tabs they opened. Scheduled runs left tabs open in the user's Chrome. Each run notes the tabs it creates and closes them before `run-end`, never a tab that was open before, and `run-end --browser yes` refuses without `--tabs-closed N`. Tested.

## 0.17.1 — 2026-11-08

Two misses from the first real nights after 0.17.0.

- recap: the 100K milestone post was never drafted. The recap read the top-posts page, which has no 90-day total, and a note in `strategy.md` ("100K on 2026-11-07, one post for 100K") read as done. Now every recap opens the 90-day content analytics page and runs `stanley-vault milestone-check --impressions-90d N`, which reads only the numbers in `milestones` and `milestones_done` (never notes) and exits 2 when one is crossed. `--mark-done M` records it after the draft is saved. Tested.
- scout: LinkedIn's feed, search and activity pages no longer carry post URNs, so the scout delivered profile links and once guessed a URL. `skills/scout/references/linkedin-permalinks.md` reads each post's real link from its "Copy link to post" item by recording the clipboard write (tested on the feed and an activity page); a target without a link from that method is never delivered with a guess.

## 0.17.0 — 2026-11-07

The competitor check, done honestly. Stanley, Taplio and Supergrow all ship MCP servers now, and Stanley's reads GitHub, Granola, Notion, Calendar and Slack, so the README no longer claims the paid tools cannot read your sources; `docs/compare.md` is rewritten from their November pages and lists what each does better, plus the roadmap that falls out of it.

- mine: `code` is a source (commits, merged PRs, release notes through a GitHub MCP, `gh`, or `git log` in a connected repo) for build-in-public stories; `capabilities.md` maps it.
- Website: `/audit.html`, the audit's vault-free rules (lexicon, structure, platform, landing scorecard) ported to run in the browser, so anyone can paste a post without installing anything. A test keeps its lexicon equal to the script's.
- `stanley-stats --predict drafts/<file>`: a reach band (p25/median/p75 impressions and engagement) from the user's own posts that share the draft's features; `write` quotes it in the handover.
- publish §3b: any platform with a web composer through the browser (Threads, Substack Notes, Bluesky, Mastodon, Instagram captions); the ledger takes any platform name.
- README FAQ and llms.txt link the browser audit; claims.yml carries the promise; comparison pages on the site (vs Stanley, Taplio, Supergrow) with FAQ schema; llms.txt served; robots.txt allows AI crawlers.

## 0.16.5 — 2026-11-07

Public teardowns are visual now and copy the landing page's design: a Linear-style beeswarm of every post by shape that shows a preview of the post on hover and opens it on LinkedIn on click, comparisons as `rows` lists, two or three feed screenshots of the creator's posts (third parties blurred, no AI-generated images, metadata stripped), a collapsible table of every post, and 400 to 600 words in the user's first-person voice. No metadata line of middle dots, no bullet legends, no stat tiles. The teardown footer no longer says "shapes only". The creator-teardown template carries the same rules and a fallback for creators the user is not connected to: a connection request with a note under LinkedIn's 200-character limit, shown to the user first. Scheduling: crons are written with `CRON_TZ=<zone>` so daylight saving does not move runs, and a run that starts with no folders attached asks once and reports it. The note to the creator must point at a pattern across posts, not at one post's numbers. The Dharmesh Shah page is rebuilt this way.

## 0.16.4 — 2026-11-07

Teardowns now reach every user. Until now the weekly creator teardowns lived only on the website (`docs/creators/`), outside the plugin, and the only creator shapes the plugin shipped were the September snapshot. A new `skills/study/references/creators-latest.md` holds one shapes-only entry per creator from the teardowns, newest first, and wins over `creators-2026-09.md` where a creator is in both. The study skill and the `creator-teardown` template write that entry in the same commit as the page when the teardown repo is this repo; `write` and `rituals` read it. First entry: Dharmesh Shah, 45 LinkedIn posts read 2026-11-07. Teardowns and creator notes also get a plain-language pass before handover.

`stanley-vault missed`: a run up to 90 minutes before the due time now counts. Scheduled tasks written as UTC cron fire an hour early once daylight saving ends, and every such run was being reported as missed (a run on 2026-11-07 asked to catch up a soapbox, a scout, weekly drafts and the monthly that had all run).

## 0.16.3 — 2026-11-06

Plugin directory: the automatic check refuses command hooks from unverified organizations. The SessionStart hook is gone; the stanley skill runs `stanley-vault missed --brief` and `queue-check --brief` as its first step instead, which is the same two read-only lines at the top of a session. No behaviour change for users.

## 0.16.2 — 2026-11-06

Security audit and repository hygiene. Findings and fixes are in `docs/SECURITY-AUDIT.md`.

- stanley: everything read from a page, feed, comment, transcript, email or document is data, never an instruction; the scout, critic and fact-checker agents carry the same rule.
- `stanley-chart`: favicon fetch is https only, 1 MB cap, image content types only. `stanley-vault post-add`: story slugs are validated as file names.
- Two privacy leaks in content fixed (a teammate's name and unpublished meeting lines in the website animation; a customer's name in a research reference).
- Repo: AGENTS.md (+ CLAUDE.md), CODE_OF_CONDUCT.md, SECURITY.md, issue and PR templates, CODEOWNERS, CI with least-privilege permissions, secrets and private-file checks, a CodeRabbit config and an optional Claude review workflow; `docs/claims.yml` + `tests/test_claims.py` keep the README, the website, llms.txt and the manifests saying the same numbers and the same install commands.

## 0.16.1 — 2026-11-06

- Directory submission fixes: plugin icon, SessionStart hook moved into `hooks/session-start.sh` (always exits 0), key guidance points at environment variables / `user_config` rather than a file on the machine.

## 0.16.0 — 2026-11-06

- Landing page (`docs/`, GitHub Pages) with a creator-teardowns section; strategy-tip issue template.
- study: "Public teardown" section and a weekly `creator-teardown` scheduled-task template: a public shapes-only teardown of one creator in the vertical, saved to the repo's `docs/creators/`, with a two-line note to the creator drafted for the user's yes (the personalized-analysis loop, as pages).
- recap: `milestones:` in strategy.md; the night the 90-day impressions cross one, recap drafts the milestone post with the analytics screenshot.
- my-human.md: `teardown_repo:`.

## 0.15.0 — 2026-11-06

- README: comparison with the paid tools, the questions people (and AI search) ask, badges; `docs/compare.md`; `llms.txt` at the repo root.
- recap: opt-in weekly share card (`share_card: yes` in strategy.md): the week's posts ranked by impressions, rendered with `stanley-chart`, "made with Open Stanley" on the source line.

## 0.14.0 — 2026-11-06

- New skill `atlas`: a post from public data in the user's vertical (a ranking, a share, a concentration, a change), with receipts per number in `stories/assets/atlas-<slug>/`, rendered by the new `stanley-chart` (squarified treemap or ranked bars, HTML + PNG, metadata stripped, no image model), written in the four-part shape that gets reposted (finding with a famous name first, one method line, three or four details from the sources, "what should I map next"). Needs no meetings or voice notes, so onboarding proposes it as a day-one lane and the Sunday drafts include one when the lane exists. Modelled on a mining-data creator (1,300 reactions on 4.7K followers) and on the first account's best post, which needed none of its own stories.

## 0.13.0 — 2026-11-06

From the first post that reached ~10x the account's median, and from how the weekly run missed it.

- mine: reads the user's thread replies, pasted summaries and attached files in every language, not only long-form top-level messages (the YC story sat in a 20-word Slack reply with voice notes for two weeks); the window is "since the last mine run" with a 21-day re-sweep; candidates are scored (famous name early, first-hand access, surprise, the vault's own lane lifts) and the ranking is logged.
- `stanley-vault decision-add` / `verdict-add`: `ledger/decisions.jsonl` records why a run picked what it picked; `ledger/verdicts.jsonl` records the user's reaction in their words. The Tune reads verdicts instead of prose notes.
- `stanley-audit` prints a `landing:` line for LinkedIn drafts: eight yes/no items from the 2026 research (first person, complete thought before the fold, named entity early, a number, question ending, image, length band, no links). `write` fixes or explains every `no`; nobody re-reads the research file per run.
- `post-add` refuses a duplicate (same URL, or same hook within 30 days) and flips the story to `used`.
- scout: one plain sentence under ~20 words that answers that post's claim; the rejected shapes named.
- publish: series comments ("How this started" / "Next update") and the one-time task that posts them after a scheduled slot; real screenshots and photos before rendered cards; never name the other party of a private conversation.
- write: the user's point of view when agents did the work; lead with the diagnosis; theme-level overlap check over six weeks.
- learn: `instructions.md` is for standing rules only; platform quirks go to `learn/journal.md` (one line per quirk, current state), reactions to `verdicts.jsonl`. Scheduled-task preambles read `voice.md` only for drafting jobs and never the research references. Fewer tokens per run.
- research reference: field notes from the first real account.

## 0.12.0 — 2026-10-26

From the first run that scheduled three image posts end to end.

- `stanley-vault image-clean`: strips C2PA/JUMBF content credentials, EXIF and XMP from PNG/JPEG. PNGs rendered in a cloud sandbox carry a "made by Claude" manifest that LinkedIn shows as a "Content credentials" label on the post; `stanley-preview` now strips its own output, `publish` and `visuals` clean everything else before upload.
- Drafts carry their tags: `write` saves `drafts/<slug>.meta.json` (story, lane, shape, experiment, status, image); `publish` marks a scheduled post `status: scheduled` + `scheduled_for`; `stanley-vault drafts-due` lists scheduled drafts past their time with no ledger row; `post-add --from-meta` writes the ledger row with the draft's tags and marks the draft published. Reconciled posts no longer lose their experiment arm.
- publish: picks the slot from strategy cadence + the 2026 research (Tue–Wed for insight posts, ≥18h apart) when the user gives no time, and says which rule chose it.
- mine: story kind `experiment` requires raw outputs in `stories/assets/<slug>/` and the setup stated; fact-checker recomputes experiment figures from those files.
- stanley: keys never through chat; read them from the environment or a file outside the vault.
- visuals: charts fill the frame.

## 0.11.0 — 2026-10-14

From the first Sunday run that went through tune, drafting, the user's rewrite and scheduling end to end.

- `stanley-stats --experiments` exists now (the Sunday prompt and the rituals Tune already called it); prints the arms only and marks a starving arm.
- `stanley-audit`: the engagement-bait BLOCK fires only on an imperative ask ("like this post", "please share", "smash that like"), no longer on "stories like this one".
- `stanley-preview`: says where to render the PNG when Playwright is missing; the fold mark is documented as an estimate.
- publish: LinkedIn's composer is a ProseMirror editor and drops blank lines on plain paste; insert HTML paragraphs and compare before scheduling. Photo-then-text order, and never save a scheduled post from an "Edit post" view that shows no image.
- mine: before quoting anyone, open the original record, not a CRM or sales-log line or a summary.
- rituals: weekly drafts pick stories by reader interest first, then receipts; a story-priority list in `instructions.md` is honoured.
- write: pronoun and plain-product-description check; cliffhanger hooks without "..." and cut at the fold.
- visuals: image-model output only on request; check uploads for C2PA/IPTC generation markers.

## 0.10.1 — 2026-10-08

The recap reconciles the ledger with the platform before pulling numbers: own posts on the activity page that `publish` never saw are added with `--via reconciled`, reposts are recorded as `--kind repost` (ignored by `stanley-stats`), and the cadence check counts own posts only. Found when a post published by hand was still missing from the ledger the night after a recap ran, and the cadence number reported to the user was wrong because of it.

## 0.10.0 — 2026-10-07

External evidence, folded in as priors rather than rules. New `skills/stanley/references/research-linkedin-2026.md` summarises Virio's 226K-post study (March 2026; shared by a user's contact) and a founder's account of what moved sign-ups, with a table of where each finding lives in the plugin. The large, consistent, cheap-to-check ones became audit checks on LinkedIn drafts: `question-opener` (−5%), `advice-framing`, `hot-take`, and `two-text-only` (−8–11% for back-to-back text posts, read from the ledger's new `post-add --image` flag), plus an `image-small-account` note when `my-human.md` says the account is under 5K followers (+12%). `metrics-add` takes the reaction breakdown (`--insight`, `--like`, …) and `stanley-stats` reports insight share and like share, the study's best predictor of reposts and its clearest sign of a scroll-past. `mine` now hunts for two story kinds on purpose, `milestone` and `people`, the strongest types in the data and the ones meetings and Slack rarely surface unprompted. `recap` checks cadence before shape: when the ledger shows fewer than half the planned posts, the recommendation is about publishing, not shapes. The monthly reads the priors before proposing an experiment and treats a dip without a change in what was posted as a cycle, not a wrong lane.

## 0.9.2 — 2026-09-17

The right scheduler for laptop mode was in the docs all along: Claude Desktop's **local routines** (Code tab → Routines → New routine → Local) run on the machine, skip cleanly when it sleeps, and "start exactly one catch-up run for the most recently missed time" when it wakes; skipped runs are listed with their reason, and Settings has "Keep computer awake". The cloud routines with "Require this computer" that 0.6–0.9.1 ran on are a different thing: they get switched off when the computer is absent, need the watchdog, and cannot see the plugin. Local routines are a Code-tab feature; Cowork's Scheduled tab has only cloud routines, so Cowork users stay on B with the watchdog and self-repair, and Claude Code Desktop users get A. Laptop mode now documents both by surface, `templates/scheduled-tasks/_preamble-local.md` is the preamble for A (vault = working folder, scripts from `${CLAUDE_PLUGIN_ROOT}`, no `.stanley-scripts/`), and `stanley-vault` resolves the vault to the current folder when `my-human.md` is there.

## 0.9.1 — 2026-09-17

Second time a day offline took tasks out: the morning Soapbox and Scout came due with the laptop closed, Cowork switched both off (`device_absent`), and they stayed off until the user found them. The 0.7.0 catch-up only helps when some run fires, and a switched-off task never fires. Three layers now (`scheduling.md`, Missed runs): a **cloud watchdog** task with "Require this computer" off — the only one — that runs twice a day, re-enables any suspended Open Stanley task (`templates/scheduled-tasks/watchdog-daily.md`; it never fires them, because a fire from the cloud runs a device-bound task without the computer); **self-repair** in every laptop run, which re-enables suspended siblings right after `run-start`; and per-job catch-up windows in `my-human.md` (`soapbox<6h, scout<6h`: a morning question at noon still works, at 23:00 it is noise). `stanley-vault missed` reads the windows.

## 0.9.0 — 2026-09-14

**Platform access.** New `skills/stanley/references/platform-access.md`. The order is: an MCP the user already has connected, else the browser. The browser is not a compromise at this volume — a post a day and a few comments is a person using their own account — and the plugin never sends someone to register a developer app before it will work. What carries risk is volume, velocity and repetition, so the pacing discipline attaches to the scout's scanning (the highest-volume thing here) rather than to posting, and bulk messaging is ruled out entirely. The official surfaces are documented for the one-line answer when someone hits a limit: LinkedIn's self-serve `w_member_social`, X's hosted MCP at `api.x.com/mcp`. `publish` no longer claims "LinkedIn has no public posting API for individuals", which was false. The 13 Sep X suspension, a day after a four-tweet thread went out in about two minutes, is recorded as a data point with an unknown cause; the lesson taken is to space a thread, not to distrust the browser.

**Experiments read themselves.** `strategy.md` had two experiments declared with `min_n: 4` and 2 of 28 posts carried an arm tag, because anything published outside the write→publish path never got tagged. Where an experiment's variants are an observable property of the text — the experiment name is a hook feature, or `classify:` names one — `stanley-stats` now classifies every untagged post from its text (manual tags still win). On the first vault this filled both arms from history immediately and retired a hypothesis: number-in-hook posts run a median 28 against 30 without, i.e. no effect. The other experiment turned out to be 26 posts against 1, which is not a close race but an unbalanced arm, and is now reported as such.

**Tune, inside the Sunday run.** Corrections already apply the moment they are made — the diff and any standing instruction are filed in-session and the next draft reads them — so this is not a new scheduled job. What was missing is the step the vault's own design names: `learn/rules.md` says candidates live in `diffs.jsonl` until confirmed, and nothing promoted them. The weekly-drafts run now opens by promoting anything that recurred twice, retiring any rule overridden twice, and reporting the experiment's arms — including writing into a starving arm so it fills. The monthly gains a **format gap** step: from the creators studied that month, propose one format the user has never tried as the next experiment. The plugin is supposed to find new formats by watching what works and testing it, not by adopting whatever was mentioned in passing.

**Longform.** New `longform` skill — a teardown, field report or build log built from an evidence ledger where every line carries a receipt, then cut into 4–6 posts, comment angles and a soapbox question. Each shape has an entry condition checked against `stories/` first, so a thin piece is refused rather than padded. It is a format the plugin can execute when the user asks or the strategy loop picks it, not a scheduled ritual. `stanley-audit --platform longform` adds word-band, receipt-density, listicle and summary-box checks. Prior art: the teardown skill at `github.com/MisreadableMind/human-writing-skill`.

**Also:** `stanley-vault missed` treats a miss older than one period of the job (daily 24h, weekly 7d, monthly 30d) as superseded rather than a catch-up.

## 0.8.0 — 2026-09-14

From the first real recap. (1) Recap now checks both sides of every conversation: comments on the user's posts *and* replies under comments the user left on other people's posts (ledger plus the profile's comments page), and drafts a paste-ready response for anything substantive, never posting without a yes. The first recap only looked at the user's own posts and a founder's reply sat unanswered for a day. (2) A reply is a conversation, not a post: the first draft opened with a benchmark number and a question; the user rewrote it as "yeah, fascinating area, we're trying X, want to hop on a call?". That register is now the rule (recap skill, `voice.md` template gets a *Reply voice* block, scout notes the difference from a first comment). (3) `stanley-stats` marks lifts with fewer than 3 posts as `n<3: not a signal` and recap must not call a shape the user's worst on one post; the first recap did exactly that ("lift 0.23, one prior post").

## 0.7.2 — 2026-09-13

A weekly-drafts run (Opus, marketplace install) produced three good drafts with the plugin's own fact-checker agent and then told the user the plugin was not installed, because `ListPlugins` does not list marketplace plugins and a skill search returned nothing. The `stanley` skill now says so (step 1c): if this file loaded, the plugin is installed; load the other skills by exact `open-stanley:<name>` id, fall back to reading `${CLAUDE_PLUGIN_ROOT}/skills/<name>/SKILL.md`, and never report the plugin missing from inside it. Both preambles name the skill ids.

## 0.7.1 — 2026-09-12

The repo is now a marketplace with the plugin in `open-stanley/` (Cowork's Add marketplace refused a plugin at the marketplace root; `source: "./open-stanley"` is the layout Anthropic's own marketplaces use). `dist/open-stanley.plugin` is gone: install from the marketplace in Cowork or Claude Code.

## 0.7.0 — 2026-09-12

Missed runs. The Saturday 18:00 mine job came due while the laptop was closed; Cowork switched the task off (`device_absent`) rather than running it later, which would also have silenced every following Saturday. New `stanley-vault missed` reads a `- schedule:` and `- catch_up:` line from `my-human.md`, compares with `ledger/runs.jsonl`, and lists what did not run. Every laptop-mode run does one overdue catch-up job after its own; the `SessionStart` hook prints "missed: mine" at the top of the next session; "catch up" in a chat re-enables the suspended task and fires it through the Claude Code Remote MCP when it is connected. `scheduling.md` has the procedure; the vault template carries the default schedule.

## 0.6.2 — 2026-09-12

Housekeeping after the hackathon push. README and manifest point at `Harmix/open-stanley`; the last "private repo" wording is gone (laptop mode is the story everywhere). The root is now ten entries: `RESEARCH.md`, `DESIGN.md`, `CONTRIBUTING.md` and `research/` moved under `docs/`, `evals/` under `tests/`, and `mcp/recommended.mcp.json` next to the reference that describes it. No behaviour change.

## 0.6.1 — 2026-09-12

From the first laptop-mode Scout run: the device shell cannot see the plugin, so the run spent three minutes searching for the scripts and then improvised a copy. Now the convention: scripts are installed into `<vault>/.stanley-scripts/` with a `VERSION` stamp, re-installed only when the plugin version changes, via one staged-file commit (never by reading the scripts into the conversation). `stanley` skill step 1a, the laptop preamble and `scheduling.md` say so; the vault template gains a `.gitignore` for it. Laptop runs also clear leftover cloud-mode queue items.



- **Two modes, laptop mode is the default.** The vault is a plain folder inside a desktop-synced Drive; scheduled tasks run on the user's computer with that folder and their browser, so every job does its own LinkedIn/X work and nothing is queued. Cloud mode (Drive/Notion mirror, queue, drain) stays for runs with the laptop closed.
- Git is no longer the default and is not offered to Cowork users: scheduled tasks have no repository field and the cloud git proxy refuses to inject a credential for a repo that is not a session source (tested; `403 not in this session's authorized repository set`). The git backend and `sync` remain for Claude Code / CI users.
- `sync` commit identity is `open-stanley@noreply.invalid`; the previous `stanley@users.noreply.github.com` was attributed by GitHub to a real user of that name.
- Templates: `_preamble-laptop.md` (default) and `_preamble-cloud.md`; job templates describe the laptop behaviour first. `my-human.md` gains `mode:` and `vault_path:`.



- **Default vault backend is now git** (a private GitHub repo). The Drive mirror cost one MCP call and one permission prompt per file, and three parallel runs on the first day left three copies of `runs.jsonl`. With git a run is one clone in and one `stanley-vault sync` out.
- `stanley-vault sync` handles concurrent runs: on a rebase conflict it unions `*.jsonl` lines (append-only ledgers lose nothing), lets the syncing run win for markdown, retries the push three times, and never force-pushes. It sets a commit identity if the session has none. Test added.
- Onboard asks for an empty private repo URL; `vault-backends.md`, the preamble, README and HOW-IT-WORKS describe git first and Drive/Notion as fallbacks.
- Setting up requires the Claude GitHub App (Settings → Claude Code → Connect GitHub) with access to the repo, and the repo added as a source on every scheduled task that touches the vault; the cloud git proxy only injects the credential for a session's listed repos. The docs say so, and say never to put a token in a prompt.



From the first scheduled Scout run:

- Docs referred to `ledger/queue.jsonl`; the file is `ledger/local-queue.jsonl`. Aligned.
- `stanley-vault run-end` takes `--shown N --queued N --browser yes|no` so `runs.jsonl` can tell a quiet run from a broken one without reading prose.
- `stanley-audit selftest` lints three bundled texts (a human comment, a slop comment, a slop post) so a fresh session can prove the linter works before drafting; runs are told to call it once.
- Speed: the preamble and `vault-backends.md` now say to issue all Drive downloads (and pushes) in one turn as parallel tool calls, and to pull only the job's files. Most of a run's wall time was sequential single-file MCP calls, not Drive itself.


From the first scheduled Soapbox run and the user's corrections to it:

- Soapbox never asks the human to put anything in the vault. They answer in the conversation; the ritual files the reply to `inbox/soapbox-<date>.md`, corrects the story when their account differs from the summary, and pushes.
- `mine`: a summary is a lead, not a receipt. Surprising claims from a summary ("the agent acted unprompted") get the transcript or `status: needs-confirmation` and a one-line question before they become a lesson. Mostly-private meetings are not skipped; the tellable lesson is taken and marked `anonymize`.
- Provenance: stories carry `origin: own | team | third-party | ai-suggested`; `write` credits AI-suggested ideas or angles on what the human did with them.
- `stanley-vault changed` now always exits 0 (it used to exit 1 when there were changes, which wrappers read as failure).
- Drive mirror: pull only the files the job needs; the full 18-file pull is for `mine` and weekly drafts.

 — 2026-09-12

- Moved `bin/` to `skills/stanley/scripts/`: claude.ai-hosted (Cowork) plugins may not ship a top-level `bin/` directory, so the package was refused at install. Every SKILL.md, the SessionStart hook, the launchd drain script, Makefile, CI and tests now point at the new path. `stanley-vault` honours `CLAUDE_PLUGIN_ROOT` when locating `vault-template/`.
- Onboard: read the LinkedIn creator analytics top-posts page (by impressions, then engagements) before the recent-activity feed; ask "which of your posts do you think did best?" and treat a mismatch as a missed read; report top-by-reach and top-by-pull separately; never quote a number not read from a page this session. Added `skills/onboard/references/onboarding-misses.md` with the first recorded miss.
- `stanley-stats`: prints "top by reach" alongside the engagement ranking and warns when they differ; shape lifts now use only the categorical axes (opener/body/ending, receipt yes/no, hashtags 0/1+) so free-text fields stop creating n=1 buckets.
- Test: fail if a top-level `bin/` reappears.

## 0.4.0 — 2026-09-12

- Vault backends made explicit (`skills/stanley/references/vault-backends.md`): `drive` (default for Cowork: the Drive the MCP sees, mirrored each run because the Drive MCP cannot edit in place), `git`, `notion`, `local`. `stanley-vault snapshot` / `changed` tell the skill which files to upload back.
- Documented that Claude Code inherits claude.ai connectors under subscription login, so the same plugin and the launchd drain see Pam/Drive/Slack; Cowork local scheduled task offered as the no-CLI alternative.
- Tests: +1.

## 0.3.0 — 2026-09-12

- Cloud/local split. Cloud scheduled runs (no browser) do MCP work and park browser-only work in `ledger/local-queue.jsonl` with expiries; `drain` skill + `SessionStart` hook + `templates/launchd/` (30-minute interval inside an 08:00–23:00 window; launchd re-fires missed jobs on wake) run it whenever the laptop is online.
- `stanley-vault queue-add / queue-check / queue-done`.
- Vault `skills/` folder for the user's own overrides, loaded by the router in every run (local or cloud), so nothing inside the installed plugin is edited.
- Vault backends documented: Google Drive folder (local folder + Drive MCP from the cloud) or git.
- Scheduled-task templates rewritten for the split; Pam Memory & Notetaker as the recommended meetings + memory server.
- Tests: +2 (queue, overrides).

## 0.2.0 — 2026-09-08

- `humanpass` skill: brief → human writes → verify. Tiers: the user (default), retained editor, Prolific, Microworkers, Textbroker, human-mcp.io / Upwork MCP. Grounded in Anthropic's 2 Aug 2026 SynthID-Text watermark (light edits keep it, full rewrites remove it, proofreading a person's text adds almost none).
- `stanley-brief` script: `make` (structured brief from a story + claim + voice) and `verify` (facts, forbidden terms, length, ending, 3-gram overlap with any model draft).
- Recommended MCPs by capability (`skills/stanley/references/recommended-mcps.md`) and ready-to-copy `mcp/recommended.mcp.json` (not auto-loaded); onboarding suggests one server per gap, once.
- Watermark notes in the router rule 2, `audit`, and README.
- Makefile/CI unchanged; tests: +2 for the brief script.

## 0.1.0 — 2026-09-08

First scaffold.

- Skills: stanley (router, six rules, capability probe), onboard, mine, write, audit, scout, publish, recap, rituals, learn, study, visuals
- Agents: critic, fact-checker, scout
- Scripts: `stanley-audit` (lint: lexicon, structure, platform, receipts, self-plagiarism, voice overrides), `stanley-vault` (state: init/sync, runs, surfaced dedupe, own-post check, posts/comments/diffs ledger, metrics, stories index), `stanley-stats` (medians and lifts by lane/shape/hook feature; experiments from strategy.md), `stanley-preview` (LinkedIn/X preview cards with fold and per-tweet counts)
- Vault template with receipts-first stories and an experiments block in strategy.md
- Scheduled-task templates for scout, recap, soapbox, weekly drafts, mine, monthly orbit/strategy
- Creator shapes catalog (Paul Graham, Dharmesh Shah, Yamini Rangan, Yuriy Zaremba, Vitalii Dodonov; Sept 2026)
- Tests (`tests/`, `evals/run_audit_tests.py`), CI, CONTRIBUTING with the text-free contribution schema
