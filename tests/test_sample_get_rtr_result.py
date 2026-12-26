"""Tests for samples/rtr/get_rtr_result.py.

The sample is run as a script with a mocked FalconPy module, so no API
credentials or network access are required.
"""
import runpy
import sys
import types
from pathlib import Path

SAMPLE = Path(__file__).resolve().parent.parent / "samples" / "rtr" / "get_rtr_result.py"


def install_fake_falconpy(monkeypatch, responses):
    calls = []

    class RealTimeResponseAdmin:
        def __init__(self, **_kwargs):
            pass

        def check_admin_command_status(self, **kwargs):
            calls.append(kwargs)
            return responses.pop(0)

    fake = types.ModuleType("falconpy")
    fake.RealTimeResponseAdmin = RealTimeResponseAdmin
    fake.__version__ = "test"
    monkeypatch.setitem(sys.modules, "falconpy", fake)
    monkeypatch.setattr(sys, "argv", [
        "get_rtr_result.py",
        "-k", "key",
        "-s", "secret",
        "-c", "request-1,request-2",
        "-q", "2",
    ])
    return calls


def test_sequence_is_passed_as_sequence_id(monkeypatch):
    response = {"status_code": 200, "body": {"resources": [{"stdout": "ok", "stderr": ""}]}}
    calls = install_fake_falconpy(monkeypatch, [response, response])

    runpy.run_path(str(SAMPLE), run_name="get_rtr_result_sample")

    assert calls == [
        {"cloud_request_id": "request-1", "sequence_id": "2"},
        {"cloud_request_id": "request-2", "sequence_id": "2"},
    ]


def test_error_response_without_resources_is_reported(monkeypatch, capsys):
    response = {
        "status_code": 403,
        "body": {"errors": [{"code": 403, "message": "access denied"}]},
    }
    calls = install_fake_falconpy(monkeypatch, [response, response])

    runpy.run_path(str(SAMPLE), run_name="get_rtr_result_sample")

    assert calls == [
        {"cloud_request_id": "request-1", "sequence_id": "2"},
        {"cloud_request_id": "request-2", "sequence_id": "2"},
    ]
    assert "[403] access denied" in capsys.readouterr().out
