import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mcp_server"))
import server  # noqa: E402


def fake_gh(responses):
    calls = []

    def run(cmd, **kwargs):
        calls.append(cmd)
        state = cmd[cmd.index("--state") + 1] if "--state" in cmd else None
        return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(responses[state]), stderr="")

    return run, calls


def test_burndown_asks_for_every_issue(monkeypatch):
    run, calls = fake_gh({"open": [{"number": i} for i in range(40)],
                          "closed": [{"number": i} for i in range(60)]})
    monkeypatch.setattr(server.subprocess, "run", run)
    out = server.get_sprint_burndown("o/r")
    assert "Total Issues: 100" in out and "60.0%" in out
    assert all("--limit" in c for c in calls)


def test_search_handles_issue_without_body(monkeypatch):
    run, _ = fake_gh({"all": [{"number": 7, "title": "No body", "body": None}]})
    monkeypatch.setattr(server.subprocess, "run", run)
    assert "#7: No body" in server.search_docs("x", "o/r")


def test_open_tickets_lists_labels(monkeypatch):
    run, _ = fake_gh({"open": [{"number": 1, "title": "Bug", "labels": [{"name": "bug"}]}]})
    monkeypatch.setattr(server.subprocess, "run", run)
    assert "#1: Bug (Labels: bug)" in server.get_open_tickets("o/r")


@pytest.mark.parametrize("path", ["dashboard/app.py"])
def test_dashboard_runs(path):
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(str(Path(__file__).resolve().parents[1] / path), default_timeout=60).run()
    assert not at.exception
    assert [m.value for m in at.metric][-1] == "3 / 15"
