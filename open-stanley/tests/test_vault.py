import json, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
V = ROOT / "skills/stanley/scripts/stanley-vault"

def vault(*args, cwd=None, inp=None):
    return subprocess.run([sys.executable, str(V), *args], capture_output=True, text=True, cwd=cwd, input=inp)

class VaultTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.d = Path(self.tmp.name) / "v"
        r = vault("init", str(self.d), "--no-git"); self.assertEqual(r.returncode, 0, r.stderr)
        (self.d / "my-human.md").write_text("- Handles: linkedin.com/in/someone · x.com/some_one\n")
    def tearDown(self): self.tmp.cleanup()
    def v(self, *a): return vault("--vault", str(self.d), *a)
    def test_init_creates_template(self):
        for f in ["strategy.md", "voice.md", "stories/_TEMPLATE.md", "ledger", "learn/rules.md"]:
            self.assertTrue((self.d / f).exists(), f)
    def test_surfaced_dedupe_normalizes_urls(self):
        self.assertEqual(self.v("surfaced-add", "https://x.com/a/status/1", "--platform", "x").returncode, 0)
        r = self.v("surfaced-check", "https://www.x.com/a/status/1/?s=20", "https://x.com/b/status/2")
        self.assertEqual(r.returncode, 1); self.assertIn("status/1", r.stdout); self.assertNotIn("status/2", r.stdout)
    def test_is_self(self):
        self.assertEqual(self.v("is-self", "https://www.linkedin.com/in/someone/").returncode, 0)
        self.assertEqual(self.v("is-self", "@some_one").returncode, 0)
        self.assertEqual(self.v("is-self", "@stranger").returncode, 1)
    def test_milestone_check_ignores_notes_and_fires_once(self):
        """A note mentioning 100K in milestones_done must not mark it done (the 2026-11-08 miss)."""
        (self.d / "strategy.md").write_text("- milestones: 100000, 250000   # 90-day\n- milestones_done: 50000 (crossed 2026-11-06 and 100K on 2026-11-07, one post for 100K)\n")
        r = self.v("milestone-check", "--impressions-90d", "109,450")
        self.assertEqual(r.returncode, 2, r.stdout); self.assertIn("CROSSED 100000", r.stdout)
        self.assertEqual(self.v("milestone-check", "--impressions-90d", "60000").returncode, 0)
        self.assertEqual(self.v("milestone-check", "--mark-done", "100000").returncode, 0)
        r = self.v("milestone-check", "--impressions-90d", "109450")
        self.assertEqual(r.returncode, 0); self.assertIn("next 250,000", r.stdout)
    def test_calendar_and_follower_metrics(self):
        t = self.d / "t.md"; t.write_text("A hook line\n\nbody")
        url = "https://www.linkedin.com/feed/update/urn:li:activity:7539569194435141632/"
        r = self.v("post-add", "--platform", "linkedin", "--url", url, "--text-file", str(t), "--via", "manual"); self.assertEqual(r.returncode, 0, r.stderr)
        r = self.v("metrics-add", "--url", url, "--bucket", "7d", "--impressions", "900", "--followers", "4", "--link-clicks", "2"); self.assertEqual(r.returncode, 0, r.stderr)
        row = json.loads((self.d / "ledger/posts.jsonl").read_text().strip().splitlines()[-1])
        self.assertEqual(row["metrics"]["7d"]["followers"], 4); self.assertEqual(row["metrics"]["7d"]["link_clicks"], 2)
        (self.d / "drafts").mkdir(exist_ok=True)
        (self.d / "drafts/next.md").write_text("Scheduled hook\n")
        import datetime as _dt
        when = (_dt.date.today() + _dt.timedelta(days=2)).isoformat() + "T09:00"
        (self.d / "drafts/next.meta.json").write_text(json.dumps({"status": "scheduled", "scheduled_for": when, "platform": ["linkedin", "x"]}))
        (self.d / "drafts/ready.md").write_text("Ready hook\n"); (self.d / "drafts/ready.meta.json").write_text(json.dumps({"status": "ready"}))
        r = self.v("calendar", "--weeks-back", "8"); self.assertEqual(r.returncode, 0, r.stderr)
        html = (self.d / "drafts/calendar.html").read_text()
        for want in ("Scheduled hook", "Ready hook", "Content calendar"): self.assertIn(want, html)
        self.assertIn("1 scheduled, 1 ready", r.stdout)
    def test_posted_comment_and_publish_need_verification(self):
        """2026-11-08: a run said 'posted' from the comment box; the ledger now refuses an unverified posted comment or published post."""
        f = self.d / "c.txt"; f.write_text("what if the agent decides")
        self.assertNotEqual(self.v("comment-add", "--platform", "linkedin", "--url", "https://l/c", "--text-file", str(f)).returncode, 0)
        self.assertEqual(self.v("comment-add", "--platform", "linkedin", "--url", "https://l/c", "--text-file", str(f), "--skipped", "--reason", "no").returncode, 0)
        self.assertEqual(self.v("comment-add", "--platform", "linkedin", "--url", "https://l/c", "--text-file", str(f), "--verified", "reloaded, found under name, 8 -> 9").returncode, 0)
        self.assertNotEqual(self.v("post-add", "--platform", "linkedin", "--url", "https://l/p", "--text-file", str(f), "--via", "publish").returncode, 0)
        self.assertEqual(self.v("post-add", "--platform", "linkedin", "--url", "https://l/p", "--text-file", str(f), "--via", "publish", "--verified", "reloaded, first line found").returncode, 0)
    def test_browser_run_must_close_tabs(self):
        rid = self.v("run-start", "scout").stdout.strip()
        self.assertNotEqual(self.v("run-end", rid, "--delivered", "x", "--browser", "yes").returncode, 0)
        self.assertEqual(self.v("run-end", rid, "--delivered", "x", "--browser", "yes", "--tabs-closed", "2").returncode, 0)
        self.assertEqual(self.v("run-end", rid, "--delivered", "x", "--browser", "no").returncode, 0)
    def test_run_records(self):
        rid = self.v("run-start", "scout", "--promised", "3 picks").stdout.strip()
        self.assertEqual(self.v("run-end", rid, "--delivered", "2").returncode, 0)
        lines = (self.d / "ledger/runs.jsonl").read_text().splitlines()
        self.assertEqual(len(lines), 2); self.assertEqual(json.loads(lines[1])["id"], rid)
    def test_post_add_and_metrics(self):
        f = self.d / "final.txt"; f.write_text("Hook line here.\nBody.")
        r = self.v("post-add", "--platform", "linkedin", "--url", "https://l/1", "--text-file", str(f), "--lane", "founder", "--shape", "opener:event", "--experiment", "number-in-hook=without")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.v("metrics-add", "--url", "https://l/1", "--bucket", "24h", "--reactions", "5", "--comments", "2").returncode, 0)
        row = json.loads((self.d / "ledger/posts.jsonl").read_text().splitlines()[0])
        self.assertEqual(row["lane"], "founder"); self.assertEqual(row["shape"]["opener"], "event")
        self.assertEqual(row["metrics"]["24h"]["reactions"], 5); self.assertEqual(row["experiment"]["number-in-hook"], "without")
    def test_stories_index_skips_template(self):
        (self.d / "stories/one.md").write_text("---\ntopic: memory\nlesson: L\nstatus: fresh\nsource: chat:2026-09-01\n---\nbody\n")
        self.assertEqual(self.v("stories-index").returncode, 0)
        idx = (self.d / "stories/index.md").read_text()
        self.assertIn("[one](one.md)", idx); self.assertNotIn("_TEMPLATE", idx)

if __name__ == "__main__":
    unittest.main()

class SyncMergeTests(unittest.TestCase):
    def test_concurrent_runs_merge_jsonl(self):
        import tempfile
        with tempfile.TemporaryDirectory() as t:
            t = Path(t); run = lambda *a, **k: subprocess.run(a, cwd=k.get("cwd", t), check=True, capture_output=True, text=True)
            run("git", "init", "-q", "--bare", "-b", "main", "origin.git")
            run("git", "init", "-q", "-b", "main", "seed"); (t / "seed/ledger").mkdir(); (t / "seed/ledger/runs.jsonl").write_text('{"id":"base"}\n')
            run("git", "-c", "user.name=t", "-c", "user.email=t@t", "-C", "seed", "add", "-A"); run("git", "-c", "user.name=t", "-c", "user.email=t@t", "-C", "seed", "commit", "-qm", "base")
            run("git", "-C", "seed", "remote", "add", "origin", str(t / "origin.git")); run("git", "-C", "seed", "push", "-q", "-u", "origin", "main")
            run("git", "clone", "-q", str(t / "origin.git"), "a"); run("git", "clone", "-q", str(t / "origin.git"), "b")
            with open(t / "a/ledger/runs.jsonl", "a") as f: f.write('{"id":"a1"}\n')
            with open(t / "b/ledger/runs.jsonl", "a") as f: f.write('{"id":"b1"}\n')
            for d in ("a", "b"):
                r = subprocess.run([sys.executable, str(V), "--vault", str(t / d), "sync"], capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("merged ledger/runs.jsonl", r.stdout)
            lines = (t / "b/ledger/runs.jsonl").read_text().splitlines()
            self.assertEqual(sorted(lines), sorted(['{"id":"base"}', '{"id":"a1"}', '{"id":"b1"}']))


class ImageAndDraftsTests(unittest.TestCase):
    def test_image_clean_strips_c2pa_and_text_chunks(self):
        import struct, zlib
        def chunk(t, body): return struct.pack(">I", len(body)) + t + body + struct.pack(">I", zlib.crc32(t + body) & 0xffffffff)
        png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", b"\0" * 13) + chunk(b"caBX", b"jumbc2pa" * 4) + chunk(b"tEXt", b"Software\0x") + chunk(b"IDAT", b"\0") + chunk(b"IEND", b"")
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "a.png"; f.write_bytes(png)
            out = vault("image-clean", str(f)).stdout
            self.assertIn("caBX", out); self.assertIn("content credentials", out)
            self.assertNotIn(b"caBX", f.read_bytes()); self.assertNotIn(b"tEXt", f.read_bytes()); self.assertIn(b"IDAT", f.read_bytes())
            self.assertIn("removed nothing", vault("image-clean", str(f)).stdout)

    def test_drafts_due_and_post_add_from_meta(self):
        import datetime as dt
        with tempfile.TemporaryDirectory() as d:
            vault("init", d, "--no-git"); v = Path(d)
            (v / "drafts").mkdir(exist_ok=True)
            (v / "drafts/x.md").write_text("A hook line\n\nbody\n")
            past = (dt.datetime.now() - dt.timedelta(hours=3)).strftime("%Y-%m-%dT%H:%M")
            (v / "drafts/x.meta.json").write_text(json.dumps({"story": "s1", "lane": "L", "shape": {"ending": "open-question"}, "experiment": {"ending": "open-question"}, "status": "scheduled", "scheduled_for": past + " America/Toronto", "image": "x.png"}))
            (v / "drafts/future.md").write_text("Later\n"); (v / "drafts/future.meta.json").write_text(json.dumps({"status": "scheduled", "scheduled_for": "2999-01-01T09:00"}))
            out = vault("--vault", d, "drafts-due").stdout; self.assertIn("x.md", out); self.assertNotIn("future.md", out); self.assertIn("--from-meta", out)
            vault("--vault", d, "post-add", "--platform", "linkedin", "--url", "https://l/1", "--text-file", str(v / "drafts/x.md"), "--from-meta", str(v / "drafts/x.meta.json"), "--via", "reconciled")
            row = json.loads((v / "ledger/posts.jsonl").read_text().strip().splitlines()[-1])
            self.assertEqual(row["lane"], "L"); self.assertEqual(row["experiment"], {"ending": "open-question"}); self.assertEqual(row["stories"], ["s1"]); self.assertEqual(row["image"], "image"); self.assertEqual(row["date"], past[:10])
            self.assertEqual(json.loads((v / "drafts/x.meta.json").read_text())["status"], "published")
            self.assertIn("no scheduled drafts", vault("--vault", d, "drafts-due").stdout)


class DecisionsAndDedupeTests(unittest.TestCase):
    def test_post_add_refuses_duplicate_and_flips_story(self):
        with tempfile.TemporaryDirectory() as d:
            vault("init", d, "--no-git"); v = Path(d)
            (v / "stories").mkdir(exist_ok=True); (v / "stories/s1.md").write_text("---\ntopic: a\nstatus: fresh\n---\nbody\n")
            (v / "drafts").mkdir(exist_ok=True); (v / "drafts/p.md").write_text("A hook\n\nbody\n")
            r = vault("--vault", d, "post-add", "--platform", "linkedin", "--url", "https://l/1", "--text-file", str(v / "drafts/p.md"), "--story", "s1", "--via", "publish", "--verified", "reloaded, found")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("status: used", (v / "stories/s1.md").read_text())
            r = vault("--vault", d, "post-add", "--platform", "linkedin", "--url", "https://l/1", "--text-file", str(v / "drafts/p.md"), "--via", "reconciled")
            self.assertNotEqual(r.returncode, 0); self.assertIn("already in the ledger", r.stderr + r.stdout)
            self.assertEqual(len((v / "ledger/posts.jsonl").read_text().strip().splitlines()), 1)

    def test_decision_and_verdict_logs(self):
        with tempfile.TemporaryDirectory() as d:
            vault("init", d, "--no-git"); v = Path(d)
            r = vault("--vault", d, "decision-add", "--job", "weekly-drafts", "--candidates", '[{"slug":"a","score":9,"why":"famous name"},{"slug":"b","score":3,"why":"feature detail"}]', "--chosen", "a", "--rule", "famous name first")
            self.assertEqual(r.returncode, 0, r.stderr)
            row = json.loads((v / "ledger/decisions.jsonl").read_text().strip()); self.assertEqual(row["chosen"], ["a"]); self.assertEqual(row["candidates"][1]["slug"], "b")
            self.assertNotEqual(vault("--vault", d, "decision-add", "--job", "x", "--candidates", "not json").returncode, 0)
            r = vault("--vault", d, "verdict-add", "--kind", "draft", "--ref", "drafts/a.md", "--verdict", "bad", "--reason", "not interesting")
            self.assertEqual(r.returncode, 0, r.stderr); self.assertIn('"verdict": "bad"', (v / "ledger/verdicts.jsonl").read_text())
