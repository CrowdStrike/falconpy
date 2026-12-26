"""Tests for samples/rtr/get_host_uptime.py polling and error handling.

The sample module is loaded with a mocked FalconPy module, and the polling
functions are exercised directly without API communication.
"""

import runpy
import sys
import types
from pathlib import Path

SAMPLE = (
    Path(__file__).resolve().parent.parent / "samples" / "rtr" / "get_host_uptime.py"
)


def load_sample(monkeypatch):
    fake = types.ModuleType("falconpy")
    for name in ("Hosts", "RealTimeResponse", "RealTimeResponseAdmin"):
        setattr(fake, name, type(name, (), {}))
    monkeypatch.setitem(sys.modules, "falconpy", fake)
    return runpy.run_path(str(SAMPLE), run_name="get_host_uptime_sample")


class FakeAdmin:
    def __init__(self, result):
        self.result = result
        self.calls = 0

    def check_admin_command_status(self, cloud_request_id):
        self.calls += 1
        if self.calls > 2:
            raise AssertionError("polling loop did not terminate")
        return self.result

    def execute_admin_command(self, **kwargs):
        return {
            "status_code": 201,
            "body": {"resources": [{"cloud_request_id": "request-1"}]},
        }


class FakeRTR:
    def __init__(self):
        self.deleted = []

    def init_session(self, device_id, queue_offline):
        return {
            "status_code": 201,
            "body": {"resources": [{"session_id": "session-1"}]},
        }

    def delete_session(self, session_id):
        self.deleted.append(session_id)
        return {"status_code": 204}


def run_uptime(monkeypatch, admin):
    sample = load_sample(monkeypatch)
    rtr = FakeRTR()
    detail = [{"hostname": "host1", "device_id": "aid1", "platform_name": "linux"}]
    results = sample["retrieve_uptimes"](detail, rtr, admin)
    return results, rtr


def test_completed_empty_output_terminates(monkeypatch):
    admin = FakeAdmin(
        {
            "status_code": 200,
            "body": {"resources": [{"stdout": "", "stderr": "", "complete": True}]},
        }
    )

    results, rtr = run_uptime(monkeypatch, admin)

    assert admin.calls == 1
    assert rtr.deleted == ["session-1"]
    assert results == {"host1 [aid1]": ""}


def test_error_response_is_reported_without_crashing(monkeypatch, capsys):
    admin = FakeAdmin(
        {
            "status_code": 403,
            "body": {"errors": [{"code": 403, "message": "access denied"}]},
        }
    )

    results, rtr = run_uptime(monkeypatch, admin)

    assert admin.calls == 1
    assert rtr.deleted == ["session-1"]
    assert results == {}
    assert (
        "Unable to retrieve RTR uptime result for host1 [aid1]: access denied"
        in capsys.readouterr().out
    )


def test_normal_output_is_returned(monkeypatch):
    admin = FakeAdmin(
        {
            "status_code": 200,
            "body": {
                "resources": [
                    {"stdout": "up 1 day, 2:03", "stderr": "", "complete": True}
                ]
            },
        }
    )

    results, rtr = run_uptime(monkeypatch, admin)

    assert admin.calls == 1
    assert rtr.deleted == ["session-1"]
    assert results == {"host1 [aid1]": "up 1 day, 2:03"}
