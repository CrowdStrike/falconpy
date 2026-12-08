# test_aspm_path_id.py
# Tests that the integration task ID declared as a PATH parameter reaches the route.
#
# RunIntegrationTask, RunIntegrationTaskAdmin and RunIntegrationTaskV2 all declare the
# same required "ID" path parameter on the same route family. When the ID is not
# interpolated the literal placeholder is transmitted instead, so the call is routed to
# a path the API does not serve.
#
# These tests are fully mocked -- no live credentials and no network access.
import os
import sys
import requests
from requests import Request
# Import our sibling src folder into the path
sys.path.append(os.path.abspath('src'))
# flake8: noqa=E402
from falconpy import ASPM

TASK_ROUTE = "https://api.crowdstrike.com/aspm-api-gateway/api/v1/integration_tasks"


class FakeResponse:
    """Minimal stand-in for a requests response."""

    status_code = 200
    headers = {"Content-Type": "application/json"}
    content = b'{"meta": {}, "resources": [], "errors": []}'
    text = '{"meta": {}, "resources": [], "errors": []}'

    def json(self):
        """Return an empty, well formed API response."""
        return {"meta": {}, "resources": [], "errors": []}


class TestIntegrationTaskPathID:
    """Every operation in the run_integration_task family must place the ID in the path."""

    def setup_method(self):
        """Create a client that never performs a token request."""
        self.falcon = ASPM(access_token="testing")
        self.sent = []
        self.original = requests.request

        def recorder(method, url, **kwargs):
            self.sent.append(Request(method, url).prepare().url)
            return FakeResponse()

        requests.request = recorder

    def teardown_method(self):
        """Restore the real requests.request."""
        requests.request = self.original

    def test_id_keyword_is_interpolated(self):
        """The documented id keyword must occupy the path segment."""
        self.falcon.run_integration_task_admin(id=42)
        self.falcon.run_integration_task_v2(id=42)
        assert self.sent == [f"{TASK_ROUTE}/42/run/admin", f"{TASK_ROUTE}/42/run/v2"]

    def test_id_parameter_is_interpolated(self):
        """The id may also arrive through the parameters dictionary."""
        self.falcon.run_integration_task_admin(parameters={"id": 77})
        self.falcon.run_integration_task_v2(parameters={"id": 77})
        assert self.sent == [f"{TASK_ROUTE}/77/run/admin", f"{TASK_ROUTE}/77/run/v2"]

    def test_missing_id_is_refused(self):
        """A missing ID is a caller error and must not reach the wire."""
        assert self.falcon.run_integration_task_admin()["status_code"] == 400
        assert self.falcon.run_integration_task_v2()["status_code"] == 400
        assert self.sent == []

    def test_sibling_operations_are_unchanged(self):
        """The operations that already interpolated the ID keep the same routes."""
        self.falcon.run_integration_task(id=42)
        self.falcon.update_integration_task(id=42)
        self.falcon.delete_integration_task(id=42)
        assert self.sent == [f"{TASK_ROUTE}/42/run", f"{TASK_ROUTE}/42", f"{TASK_ROUTE}/42"]


class TestIntegrationTaskV2Body:
    """run_integration_task_v2 must send the body it builds, like its siblings."""

    def setup_method(self):
        """Record the JSON body of each request instead of sending it."""
        self.falcon = ASPM(access_token="testing")
        self.bodies = []
        self.original = requests.request

        def recorder(method, url, **kwargs):
            self.bodies.append(kwargs.get("json"))
            return FakeResponse()

        requests.request = recorder

    def teardown_method(self):
        """Restore the real requests.request."""
        requests.request = self.original

    def test_keyword_body_is_sent(self):
        self.falcon.run_integration_task_v2(id=42, task_id=42, category="sast")
        assert self.bodies[-1]["task_id"] == 42
        assert self.bodies[-1]["category"] == "sast"

    def test_full_body_is_sent(self):
        self.falcon.run_integration_task_v2(id=42, body={"task_id": 7})
        assert self.bodies[-1] == {"task_id": 7}
