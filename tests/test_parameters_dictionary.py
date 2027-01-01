"""
test_parameters_dictionary.py - The parameters dictionary passed by a caller is not modified
"""
import os
import sys
from unittest.mock import patch
import requests

# Authentication via the test_authorization.py
sys.path.append(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
# Classes to test - manually imported from sibling folder
from src.falconpy import APIHarnessV2, Hosts


def _response(body):
    resp = requests.Response()
    resp.status_code = 200
    resp.headers["Content-Type"] = "application/json"
    resp._content = body
    return resp


def _sent_parameters(call):
    """Run the passed call with requests mocked and return the query string of each request."""
    sent = []

    def fake_request(*args, **kwargs):  # pylint: disable=W0613
        sent.append(dict(kwargs.get("params") or {}))
        return _response(b'{"meta": {}, "resources": [], "errors": []}')

    with patch("requests.request", fake_request):
        call()

    return sent


class TestParametersDictionary:
    def test_service_class_reused_parameters(self):
        hosts = Hosts(access_token="token")
        parameters = {"filter": "platform_name:'Windows'"}

        def calls():
            hosts.query_devices_by_filter(parameters=parameters, offset=100, limit=5)
            hosts.query_devices_by_filter(parameters=parameters)

        sent = _sent_parameters(calls)
        assert sent[0] == {"filter": "platform_name:'Windows'", "offset": 100, "limit": 5}
        assert sent[1] == {"filter": "platform_name:'Windows'"}
        assert parameters == {"filter": "platform_name:'Windows'"}

    def test_uber_class_reused_parameters(self):
        falcon = APIHarnessV2(access_token="token")
        parameters = {"filter": "platform_name:'Windows'"}

        def calls():
            falcon.command("QueryDevicesByFilter", parameters=parameters, offset=100)
            falcon.command("QueryDevicesByFilter", parameters=parameters)

        sent = _sent_parameters(calls)
        assert sent[0] == {"filter": "platform_name:'Windows'", "offset": 100}
        assert sent[1] == {"filter": "platform_name:'Windows'"}
        assert parameters == {"filter": "platform_name:'Windows'"}

    def test_action_name_keyword_is_still_sent(self):
        hosts = Hosts(access_token="token")
        parameters = {}

        sent = _sent_parameters(
            lambda: hosts.perform_action(action_name="contain", ids="123", parameters=parameters)
            )
        assert sent == [{"action_name": "contain"}]
        assert parameters == {}
