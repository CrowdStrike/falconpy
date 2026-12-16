# test_payload_none_integer_keywords.py
# Tests that integer keywords passed as None are left out of payloads instead of raising [Issue 1541].
#
# Follow-up to the aggregate_payload fix: the same ">= 0" comparison raised a TypeError on None in
# these builders, which the Service Classes reported as "Keyword arguments are required".
#
# These tests are fully mocked -- no live credentials and no network access.
import json
import os
import sys
from unittest.mock import MagicMock
import pytest
# Import our sibling src folder into the path
sys.path.append(os.path.abspath('src'))
# flake8: noqa=E402
from falconpy import FalconXSandbox, RealTimeResponse
from falconpy._payload import (
    aws_registration_payload,
    azure_registration_payload,
    command_payload,
    cspm_policy_payload,
    cspm_registration_payload,
    falconx_payload,
    ioa_custom_payload
    )
import falconpy._util._functions as _funcs

# (builder, keyword, lowest value the builder sends)
CASES = [
    pytest.param(cspm_registration_payload, "years_valid", 0, id="cspm_registration-years_valid"),
    pytest.param(cspm_policy_payload, "policy_id", 0, id="cspm_policy-policy_id"),
    pytest.param(ioa_custom_payload, "rulegroup_version", 0, id="ioa_custom-rulegroup_version"),
    pytest.param(ioa_custom_payload, "disposition_id", 0, id="ioa_custom-disposition_id"),
    pytest.param(command_payload, "id", 0, id="command-id"),
    pytest.param(azure_registration_payload, "years_valid", 0, id="azure_registration-years_valid"),
    pytest.param(falconx_payload, "environment_id", 1, id="falconx-environment_id"),
    pytest.param(aws_registration_payload, "rate_limit_reqs", 0, id="aws_registration-rate_limit_reqs"),
    pytest.param(aws_registration_payload, "rate_limit_time", 0, id="aws_registration-rate_limit_time"),
]


def sent_keys(payload) -> str:
    """Return the payload as JSON so a key can be looked for at any depth."""
    return json.dumps(payload)


class _FakeResponse:
    """Minimal stand-in for requests.Response."""

    status_code = 200
    headers = {"Content-Type": "application/json"}
    content = b'{"resources":[]}'

    def json(self):
        return {"meta": {}, "resources": [], "errors": []}


class TestNoneIsLeftOut:

    @pytest.mark.parametrize("builder, keyword, lowest", CASES)
    def test_none_is_left_out(self, builder, keyword, lowest):
        assert f'"{keyword}"' not in sent_keys(builder({keyword: None}))

    @pytest.mark.parametrize("builder, keyword, lowest", CASES)
    def test_lowest_value_is_still_sent(self, builder, keyword, lowest):
        assert f'"{keyword}": {lowest}' in sent_keys(builder({keyword: lowest}))

    def test_falconx_environment_id_zero_is_still_left_out(self):
        assert falconx_payload({"environment_id": 0}) == {}

    def test_rtr_negative_id_is_still_left_out(self):
        assert command_payload({"id": -1}) == {}


class TestServiceClassesSendTheRequest:
    """Before the fix these returned a 500 without sending anything."""

    @pytest.fixture
    def mock_request(self, monkeypatch):
        mock = MagicMock(return_value=_FakeResponse())
        monkeypatch.setattr(_funcs.requests, "request", mock)
        return mock

    def test_falconx_submit(self, mock_request):
        result = FalconXSandbox(access_token="testing").submit(sha256="a" * 64, environment_id=None)
        assert result["status_code"] == 200
        assert "environment_id" not in sent_keys(mock_request.call_args.kwargs["json"])

    def test_rtr_execute_command(self, mock_request):
        result = RealTimeResponse(access_token="testing").execute_command(base_command="ls", session_id="s", id=None)
        assert result["status_code"] == 200
        assert '"id"' not in sent_keys(mock_request.call_args.kwargs["json"])
