import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock


SCRIPT = Path(__file__).parents[1] / "scripts" / "ledger.py"
SPEC = importlib.util.spec_from_file_location("orchestrated_run_ledger", SCRIPT)
ledger = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ledger)


class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        ledger.HOME = self.root / "ledger"
        ledger.RUNS = ledger.HOME / "runs"
        ledger.PORT_FILE = ledger.HOME / "port"
        ledger.PID_FILE = ledger.HOME / "pid"
        ledger.INDEX = ledger.HOME / "index.html"
        ledger.ARCHIVE_CACHE.clear()
        ledger.RUNS.mkdir(parents=True)

        self.run = self.root / "project" / ".agent-runs" / "orchestrated-run" / "run-1"
        (self.run / "tickets").mkdir(parents=True)
        (self.run / "asks").mkdir()
        (self.run / "GOALS.md").write_text("## G-001\n\n### Status\nachieved\n", encoding="utf-8")

    def tearDown(self):
        self.temporary.cleanup()

    def registration(self, **extra):
        path = ledger.run_file(self.run)[2]
        data = {"run": {"id": self.run.name, "name": self.run.name,
                        "project": "project", "dir": str(self.run), **extra}}
        ledger.write_json(path, data)
        return path

    def add_answered_ask(self, invalid_page=False):
        (self.run / "tickets" / "T-001-DIS.md").write_text(
            "---\nid: T-001-DIS\ntitle: Confirm wording\ntype: Discuss/Gather Inputs\n"
            "status: resolved\npresentation: answered\nmay_withdraw_on: []\n---\n",
            encoding="utf-8",
        )
        page = self.run / "asks" / "T-001-DIS.html"
        if invalid_page:
            page.write_bytes(b"\xff")
        else:
            page.write_text(
                'summary: "Confirm wording",\nwhy: "Judgement",\n'
                'presentedAt: "2026-10-22T08:00:00Z",',
                encoding="utf-8",
            )

    def test_complete_archives_existing_registration_and_preserves_history(self):
        self.add_answered_ask()
        path = self.registration()

        with mock.patch.object(ledger, "start") as start:
            ledger.complete(self.run)

        start.assert_called_once_with(show_url=False)
        data = ledger.read_json(path)
        self.assertEqual(data["run"]["dir"], str(self.run.resolve()))
        self.assertIn("archivedAt", data["run"])
        view = ledger.run_view(path.stem, data)
        self.assertEqual(view["history"][0]["action"], "Confirm wording")

    def test_complete_recreates_a_missing_registration_as_archived(self):
        path = ledger.run_file(self.run)[2]

        with mock.patch.object(ledger, "start"):
            ledger.complete(self.run)

        data = ledger.read_json(path)
        self.assertEqual(data["run"]["dir"], str(self.run.resolve()))
        self.assertIn("archivedAt", data["run"])

    def test_register_clears_archive_marker(self):
        path = self.registration(archivedAt="2026-10-22T08:00:00Z")

        with (
            mock.patch.object(ledger, "start") as start,
            mock.patch.object(ledger, "saved_port", return_value=47400),
            mock.patch("builtins.print"),
        ):
            ledger.register(self.run)

        start.assert_called_once_with(show_url=False)
        self.assertNotIn("archivedAt", ledger.read_json(path)["run"])

    def test_resume_can_reuse_the_chat_title_without_starting_the_server(self):
        path = self.registration()
        with (mock.patch.object(ledger, "start") as start,
              mock.patch.object(ledger, "saved_port", return_value=47400),
              mock.patch("builtins.print") as output):
            ledger.show_name(self.run)
            output.assert_called_with("")
            start.assert_not_called()
            ledger.register(self.run, "ROLE email sign-in")
            ledger.complete(self.run)
            ledger.show_name(self.run)
            output.assert_called_with("ROLE email sign-in")
            ledger.register(self.run)
        run = ledger.run_view(path.stem, ledger.read_json(path))["run"]
        self.assertEqual(run["name"], "ROLE email sign-in")
        self.assertEqual(run["id"], self.run.name)

    def test_run_purpose_follows_goals_without_affecting_archive_eligibility(self):
        path = self.registration()
        goals = self.run / "GOALS.md"
        goal = "## G-001 - Resume checkout\n\n### Outcome\nInternal details\n\n### Status\nachieved\n"
        goals.write_text("# Goals\n\n" + goal)
        handler = mock.Mock(path="/runs")

        def current():
            ledger.Handler.do_GET(handler)
            return json.loads(handler.send.call_args.args[0])[0]["run"]

        self.assertEqual(current()["purpose"], "Resume checkout")
        goals.write_text("# Goals\n\n## Run purpose\n\nLet guests return to checkout.\n"
                         "Keep their choices.\n\n" + goal)
        run = current()
        self.assertEqual(run["purpose"], "Let guests return to checkout. Keep their choices.")
        self.assertTrue(run["looksComplete"])
        goals.write_text("# Goals\n\n## Run purpose\nPlan a new checkout.\n")
        self.assertEqual(current()["purpose"], "Plan a new checkout.")
        self.assertFalse(current()["looksComplete"])
        goals.write_text("# Goals\n\n## Run purpose\n\n## G-001\n### Evidence\nInternal notes")
        self.assertEqual(current()["purpose"], "")
        self.assertNotIn("purpose", ledger.read_json(path)["run"])

    def test_stale_is_derived_on_each_read_without_changing_open_asks(self):
        path = self.registration()
        self.add_answered_ask()
        ticket = self.run / "tickets" / "T-001-DIS.md"
        ticket.write_text(ticket.read_text().replace("resolved", "active").replace("answered", "presented"))
        data = ledger.read_json(path)
        now = ticket.stat().st_mtime + 6 * 86400
        with mock.patch.object(ledger.time, "time", return_value=now) as clock:
            self.assertFalse(ledger.run_view(path.stem, data)["run"]["stale"])
            clock.return_value += 1
            stale = ledger.run_view(path.stem, data)
            self.assertTrue(stale["run"]["stale"])
            self.assertFalse(stale["run"]["looksComplete"])
            self.assertEqual(stale["asks"][0]["presentation"], "presented")
            self.assertEqual(ledger.read_json(path), data)
            other = self.run / "tickets" / "T-002-RES.md"
            other.write_text("---\nstatus: active\n---\n")
            ledger.os.utime(other, (now, now))
            self.assertFalse(ledger.run_view(path.stem, data)["run"]["stale"])

    def test_stale_fallback_and_archive_exclusion(self):
        path = self.registration()
        goals = self.run / "GOALS.md"
        ledger.os.utime(goals, (1, 1))
        data = ledger.read_json(path)
        self.assertTrue(ledger.run_view(path.stem, data)["run"]["stale"])
        archived = {"run": {**data["run"], "archivedAt": "2026-12-01T00:00:00Z"}}
        self.assertFalse(ledger.run_view(path.stem, archived)["run"]["stale"])
        goals.unlink()
        self.assertFalse(ledger.run_view(path.stem, data)["run"]["stale"])

    def test_run_code_is_available_without_starting_the_ledger(self):
        run_alias = self.run / ".." / self.run.name
        with mock.patch.object(ledger, "start") as start, mock.patch("builtins.print") as output:
            ledger.show_code(run_alias)

        start.assert_not_called()
        code = output.call_args.args[0]
        self.assertRegex(code, r"^RUN-[0-9A-F]{10}$")
        self.assertEqual(code, ledger.run_code(self.run))

    def test_ledger_codes_distinguish_same_name_and_survive_archive_and_resume(self):
        path = self.registration(name="Review checkout")
        other = self.run.with_name("run-2")
        other.mkdir()
        other_data = {"run": {"name": "Review checkout", "dir": str(other)}}
        other_path = ledger.run_file(other)[2]
        ledger.write_json(other_path, other_data)
        handler = mock.Mock(path="/runs")

        ledger.Handler.do_GET(handler)
        views = {view["key"]: view["run"] for view in json.loads(handler.send.call_args.args[0])}
        code = views[path.stem]["code"]
        self.assertEqual(code, ledger.run_code(self.run))
        self.assertNotEqual(code, views[other_path.stem]["code"])

        with (
            mock.patch.object(ledger, "start"),
            mock.patch.object(ledger, "saved_port", return_value=47400),
            mock.patch("builtins.print"),
        ):
            ledger.complete(self.run)
            self.assertEqual(code, ledger.run_view(path.stem, ledger.read_json(path))["run"]["code"])
            ledger.register(self.run, "Review checkout wording")
            view = ledger.run_view(path.stem, ledger.read_json(path))
            self.assertEqual(code, view["run"]["code"])
            self.assertEqual(view["run"]["name"], "Review checkout wording")

    def test_served_legacy_ask_shows_run_code_without_changing_saved_html(self):
        path = self.registration()
        page = self.run / "asks" / "T-001-DIS.html"
        original = b'<span class="meta-value" id="run-name">Run name</span>'
        page.write_bytes(original)
        handler = mock.Mock(path=f"/r/{path.stem}/asks/{page.name}")

        ledger.Handler.do_GET(handler)

        body, kind = handler.send.call_args.args
        self.assertEqual(kind, "text/html")
        self.assertIn(ledger.run_code(self.run).encode("ascii"), body)
        self.assertIn(b'<span id="run-name">Run name</span>', body)
        self.assertEqual(page.read_bytes(), original)

    def test_current_ask_template_is_served_unchanged(self):
        path = self.registration()
        page = self.run / "asks" / "T-001-DIS.html"
        original = ledger.TEMPLATE.with_name("ask-detail.html").read_bytes()
        page.write_bytes(original)
        handler = mock.Mock(path=f"/r/{path.stem}/asks/{page.name}")

        ledger.Handler.do_GET(handler)

        handler.send.assert_called_once_with(original, "text/html")

    def test_reading_pane_uses_plain_data_from_a_matching_presentation(self):
        path = self.registration()
        self.add_answered_ask()
        ticket = self.run / "tickets" / "T-001-DIS.md"
        ticket.write_text(ticket.read_text().replace("resolved", "active").replace("answered", "presented"))
        page = self.run / "asks" / "T-001-DIS.html"
        html = r'''<script>const askPageData = {
          ticket: { id: "T-001-DIS", covered: [{id: "T-002-IMP"}] },
          presentation: {state: "presented", presentedAt: "2026-12-17T12:00:00Z"},
          ask: {summary: "Check \"the total\", }", why: "Today: two choices",
                resources: [{href: "../mocks/total.html", kind: "mock"}],
                expectedReply: { examples: ["yes", "detail",] },},
        };</script>'''
        page.write_text(html)
        view = ledger.run_view(path.stem, ledger.read_json(path))
        detail = view["asks"][0]["detail"]
        self.assertEqual(detail["ask"]["summary"], 'Check "the total", }')
        self.assertEqual(detail["ask"]["expectedReply"]["examples"], ["yes", "detail"])
        self.assertEqual(detail["covered"][0]["id"], "T-002-IMP")
        self.assertEqual(detail["ask"]["resources"][0]["kind"], "mock")
        for bad in (html.replace("T-001-DIS", "T-009-DIS"),
                    html.replace('"presented"', '"withdrawn"'),
                    html.replace('"detail"', "getAnswer()")):
            page.write_text(bad)
            self.assertNotIn("detail", ledger.run_view(path.stem, ledger.read_json(path))["asks"][0])
        page.write_text(html)
        ticket.write_text(ticket.read_text().replace("presented", "upcoming"))
        self.assertNotIn("detail", ledger.run_view(path.stem, ledger.read_json(path))["asks"][0])

    def test_archive_requires_eligibility_and_preserves_asks(self):
        path = self.registration()
        self.add_answered_ask()
        handler = mock.Mock(path=f"/r/{path.stem}/complete", headers={"X-Action-Ledger": "complete"})
        (self.run / "GOALS.md").write_text("### Status\nactive\n")
        ledger.Handler.do_POST(handler)
        self.assertEqual(handler.send_error.call_args.args[0], 409)
        self.assertNotIn("archivedAt", ledger.read_json(path)["run"])
        (self.run / "GOALS.md").write_text("### Status\nachieved\n")
        ledger.Handler.do_POST(handler)
        self.assertIn("archivedAt", ledger.read_json(path)["run"])
        self.assertEqual(len(ledger.run_view(path.stem, ledger.read_json(path))["history"]), 1)

    def test_invalid_historical_page_does_not_break_archived_view(self):
        self.add_answered_ask(invalid_page=True)
        path = self.registration(archivedAt="2026-10-22T08:00:00Z")

        view = ledger.run_view(path.stem, ledger.read_json(path))

        self.assertEqual(view["history"][0]["id"], "T-001-DIS")
        self.assertFalse(view["history"][0]["hasPage"])

    def test_answered_ask_remains_in_active_history(self):
        self.add_answered_ask()
        path = self.registration()

        view = ledger.run_view(path.stem, ledger.read_json(path))

        self.assertEqual(view["history"][0]["id"], "T-001-DIS")

    def test_archived_cache_refreshes_when_an_ask_changes(self):
        self.add_answered_ask()
        path = self.registration(archivedAt="2026-10-22T08:00:00Z")
        data = ledger.read_json(path)
        first = ledger.run_view(path.stem, data)
        (self.run / "asks" / "T-001-DIS.html").write_text(
            'summary: "Revised wording",\nwhy: "Judgement",\n'
            'presentedAt: "2026-10-22T08:00:00Z",',
            encoding="utf-8",
        )

        second = ledger.run_view(path.stem, data)

        self.assertEqual(first["history"][0]["action"], "Confirm wording")
        self.assertEqual(second["history"][0]["action"], "Revised wording")

    def test_invalid_ticket_and_goals_do_not_break_run_view(self):
        (self.run / "tickets" / "T-001-DIS.md").write_bytes(b"\xff")
        (self.run / "GOALS.md").write_bytes(b"\xff")
        path = self.registration(archivedAt="2026-10-22T08:00:00Z")

        view = ledger.run_view(path.stem, ledger.read_json(path))

        self.assertEqual(view["asks"], [])
        self.assertFalse(view["run"]["looksComplete"])

    def test_missing_run_directory_keeps_registration_visible(self):
        missing = self.root / "moved-run"
        data = {"run": {"id": "moved-run", "dir": str(missing),
                        "archivedAt": "2026-10-22T08:00:00Z"}}

        view = ledger.run_view("project--moved-run", data)

        self.assertTrue(view["run"]["dirMissing"])
        self.assertEqual(view["run"]["code"], ledger.run_code(missing))
        self.assertEqual(view["history"], [])

    def test_start_stops_if_older_server_survives(self):
        ledger.PID_FILE.write_text("123", encoding="utf-8")
        ledger.INDEX.write_text(
            '<meta name="ledger-version" content="1">old index',
            encoding="utf-8",
        )
        with (
            mock.patch.object(ledger, "running_version", return_value=ledger.VERSION - 1),
            mock.patch.object(ledger, "wait_for", return_value=False),
            mock.patch.object(ledger.os, "kill"),
        ):
            with self.assertRaises(SystemExit):
                ledger.start(show_url=False)
        self.assertIn("old index", ledger.INDEX.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
