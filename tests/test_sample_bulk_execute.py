"""test_sample_bulk_execute.py - Test the paging logic of samples/rtr/bulk_execute.py.

The sample is run as a script with mocked FalconPy service classes, so no API
communication or credentials are required.
"""
import runpy
import sys
import types
from pathlib import Path

import pytest

SAMPLE = Path(__file__).resolve().parent.parent / "samples" / "rtr" / "bulk_execute.py"


def build_fake_falconpy(batch_resources: dict, pages: dict, calls: list):
    """Create a stand-in falconpy module. Pages are keyed by (task_id, sequence_id)."""
    class Hosts:
        """Mocked Hosts service class."""

        def __init__(self, **_kwargs):
            self.auth_object = object()

        def query_devices_by_filter(self, **_kwargs):
            return {"status_code": 200, "body": {"resources": list(batch_resources)}}

        def get_device_details(self, **_kwargs):
            return {"status_code": 200,
                    "body": {"resources": [{"device_id": aid, "hostname": f"host-{aid}"}
                                           for aid in batch_resources]}}

    class RealTimeResponse:
        """Mocked RealTimeResponse service class."""

        def __init__(self, **_kwargs):
            pass

        def batch_init_sessions(self, **_kwargs):
            sessions = {aid: {"session_id": f"session-{aid}"} for aid in batch_resources}
            return {"status_code": 201, "body": {"batch_id": "batch-1", "resources": sessions}}

        def delete_session(self, session_id):
            calls.append(("delete_session", session_id))
            return {"status_code": 204}

    class RealTimeResponseAdmin:
        """Mocked RealTimeResponseAdmin service class."""

        def __init__(self, **_kwargs):
            pass

        def batch_admin_command(self, **_kwargs):
            return {"status_code": 201, "body": {"combined": {"resources": batch_resources}}}

        def check_admin_command_status(self, cloud_request_id, sequence_id):
            calls.append(("check", cloud_request_id, sequence_id))
            page = pages.get((cloud_request_id, sequence_id))
            if page is None:
                return {"status_code": 500, "body": {"resources": []}}
            return {"status_code": 200, "body": {"resources": [page]}}

    fake = types.ModuleType("falconpy")
    fake.Hosts = Hosts
    fake.RealTimeResponse = RealTimeResponse
    fake.RealTimeResponseAdmin = RealTimeResponseAdmin
    return fake


def run_sample(monkeypatch, batch_resources, pages):
    """Run the sample script against mocked services and return the recorded calls."""
    calls = []
    monkeypatch.setitem(sys.modules, "falconpy", build_fake_falconpy(batch_resources, pages, calls))
    monkeypatch.setattr(sys, "argv", ["bulk_execute.py", "-f", "host", "-k", "id", "-s", "secret"])
    runpy.run_path(str(SAMPLE), run_name="bulk_execute_sample")
    return calls


def host_result(aid, stdout, complete, task_id=None, errors=None):
    """Build one per-host entry as returned in the combined batch results."""
    return {"aid": aid, "stdout": stdout, "stderr": "", "errors": errors or [],
            "complete": complete, "task_id": task_id}


class TestBulkExecutePaging:
    """Confirm the remaining pages of output are retrieved."""

    def test_incomplete_output_is_paged(self, monkeypatch, capsys):
        """An incomplete result retrieves sequence_id 1, 2, ... until complete."""
        batch = {"a1": host_result("a1", "one|", False, "task-a1"),
                 "b2": host_result("b2", "short", True, "task-b2")}
        pages = {("task-a1", 1): {"stdout": "two|", "stderr": "", "errors": [], "complete": False},
                 ("task-a1", 2): {"stdout": "three", "stderr": "warn", "errors": [], "complete": True}}
        calls = run_sample(monkeypatch, batch, pages)
        out = capsys.readouterr().out
        assert [c for c in calls if c[0] == "check"] == [("check", "task-a1", 1), ("check", "task-a1", 2)]
        assert "one|two|three" in out
        assert "warn" in out
        assert "short" in out

    def test_sessions_closed_after_paging(self, monkeypatch):
        """Sessions must stay open until every page has been retrieved."""
        batch = {"a1": host_result("a1", "one|", False, "task-a1")}
        pages = {("task-a1", 1): {"stdout": "two", "stderr": "", "errors": [], "complete": True}}
        calls = run_sample(monkeypatch, batch, pages)
        kinds = [c[0] for c in calls]
        assert kinds.index("delete_session") > max(i for i, kind in enumerate(kinds) if kind == "check")

    def test_complete_output_is_not_paged(self, monkeypatch, capsys):
        """A complete result makes no additional status requests."""
        batch = {"a1": host_result("a1", "all of it", True, "task-a1")}
        calls = run_sample(monkeypatch, batch, {})
        assert not [c for c in calls if c[0] == "check"]
        assert "all of it" in capsys.readouterr().out

    def test_failed_page_is_reported_and_stops(self, monkeypatch, capsys):
        """A failed page request is displayed as an error and ends paging for that host."""
        batch = {"a1": host_result("a1", "one|", False, "task-a1")}
        calls = run_sample(monkeypatch, batch, {})
        out = capsys.readouterr().out
        assert [c for c in calls if c[0] == "check"] == [("check", "task-a1", 1)]
        assert "[500] Unable to retrieve output page 1." in out
        assert "one|" in out

    def test_missing_task_id_does_not_loop(self, monkeypatch, capsys):
        """An incomplete result without a task_id cannot be paged and must not loop."""
        batch = {"a1": host_result("a1", "partial", False, None)}
        calls = run_sample(monkeypatch, batch, {})
        assert not [c for c in calls if c[0] == "check"]
        assert "partial" in capsys.readouterr().out

    def test_page_limit_stops_paging(self, monkeypatch):
        """A result that never completes stops at the page limit."""
        batch = {"a1": host_result("a1", "x", False, "task-a1")}
        pages = {("task-a1", n): {"stdout": "x", "stderr": "", "errors": [], "complete": False}
                 for n in range(1, 1001)}
        calls = run_sample(monkeypatch, batch, pages)
        assert len([c for c in calls if c[0] == "check"]) == 1000


@pytest.mark.parametrize("missing", ["stdout", "stderr", "errors"])
def test_none_fields_are_tolerated(monkeypatch, capsys, missing):
    """Null stdout, stderr or errors values must not raise."""
    entry = host_result("a1", "text", True, "task-a1")
    entry[missing] = None
    run_sample(monkeypatch, {"a1": entry}, {})
    capsys.readouterr()
