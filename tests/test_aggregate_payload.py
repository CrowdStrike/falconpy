# test_aggregate_payload.py
# Tests that the integer keywords of aggregate operations (from, max_doc_count,
# min_doc_count and size) can be passed as None.
#
# These tests are fully mocked (no live credentials, no network access to the
# real CrowdStrike API) and follow the monkeypatch style used in
# tests/test_ssl_verify.py.
import os
import sys
from unittest.mock import MagicMock
import pytest
# Import our sibling src folder into the path
sys.path.append(os.path.abspath('src'))
# flake8: noqa=E402
from falconpy import Alerts
from falconpy._payload import aggregate_payload
import falconpy._util._functions as _funcs

INTEGER_KEYWORDS = ["from", "max_doc_count", "min_doc_count", "size"]


class _FakeResponse:
    """Minimal stand-in for requests.Response used by monkeypatch tests."""

    def __init__(self, status_code=200, body=None):
        self.status_code = status_code
        self.headers = {"Content-Type": "application/json"}
        self._body = body if body is not None else {"meta": {}, "resources": [], "errors": []}
        self.content = b'{"resources":[]}'

    def json(self):
        return self._body


def _mock_requests(monkeypatch):
    """Replace requests.request with a mock that answers the login and then the operation."""
    queue = iter([
        _FakeResponse(201, {"access_token": "fake_token_123", "expires_in": 1799}),
        _FakeResponse()
        ])
    mock_request = MagicMock(side_effect=lambda *a, **kw: next(queue))
    monkeypatch.setattr(_funcs.requests, "request", mock_request)
    return mock_request


class TestAggregatePayloadIntegerKeywords:
    """aggregate_payload must accept None for its integer keywords."""

    @pytest.mark.parametrize("keyword", INTEGER_KEYWORDS)
    def test_none_is_left_out(self, keyword):
        payload = aggregate_payload({"field": "severity", "type": "terms", keyword: None})
        assert payload == {"field": "severity", "type": "terms"}

    def test_all_none_is_left_out(self):
        keywords = {keyword: None for keyword in INTEGER_KEYWORDS}
        assert aggregate_payload(keywords) == {}

    @pytest.mark.parametrize("keyword", INTEGER_KEYWORDS)
    @pytest.mark.parametrize("value", [0, 5])
    def test_integer_is_kept(self, keyword, value):
        assert aggregate_payload({keyword: value}) == {keyword: value}

    @pytest.mark.parametrize("keyword", INTEGER_KEYWORDS)
    def test_negative_is_left_out(self, keyword):
        assert aggregate_payload({keyword: -1}) == {}

    def test_missing_is_left_out(self):
        assert aggregate_payload({"field": "severity"}) == {"field": "severity"}


class TestAggregateOperationWithNone:
    """A service class aggregate method must send its request when size is None."""

    def test_request_is_sent_without_the_keyword(self, monkeypatch):
        mock_request = _mock_requests(monkeypatch)
        falcon = Alerts(client_id="id", client_secret="secret")

        result = falcon.get_aggregate_alerts_v2(field="severity", type="terms", size=None)

        assert result["status_code"] == 200
        assert mock_request.call_count == 2
        sent = mock_request.call_args.kwargs
        assert sent["json"] == [{"field": "severity", "type": "terms"}]
