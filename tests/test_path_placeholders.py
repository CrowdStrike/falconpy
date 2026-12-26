# test_path_placeholders.py
# Tests that a PATH parameter replaces its placeholder in the route, whatever the placeholder is called.
#
# When a placeholder is not replaced, the request goes to a literal "{uuid}" or
# "{repository_id}", a path the API does not serve.
#
# These tests are fully mocked -- no live credentials and no network access.
import os
import sys
from string import Formatter
import pytest
# Import our sibling src folder into the path
sys.path.append(os.path.abspath('src'))
# flake8: noqa=E402
from falconpy import APIHarnessV2, CodeSecurity, CustomStorage, FalconContainer
from falconpy._endpoint import api_endpoints
from falconpy._error import PayloadValidationError
import falconpy._util._functions as functions

SCM = "/scm-integration/entities"
COLLECTIONS = "/customobjects/v1/collections"


class FakeResponse:
    """Minimal stand-in for a requests response."""

    status_code = 200
    headers = {"Content-Type": "application/json"}
    content = b'{"meta": {}, "resources": [], "errors": []}'
    text = '{"meta": {}, "resources": [], "errors": []}'

    def json(self):
        """Return an empty, well formed API response."""
        return {"meta": {}, "resources": [], "errors": []}


@pytest.fixture
def sent(monkeypatch):
    """Record each request instead of sending it."""
    requests_sent = []

    def recorder(method, url, **kwargs):
        requests_sent.append({"method": method, "url": url, **kwargs})
        return FakeResponse()

    monkeypatch.setattr(functions.requests, "request", recorder)
    return requests_sent


SERVICE_CLASS_CASES = [
    (CodeSecurity, "get_scm_connection", {"uuid": "U1"}, f"{SCM}/connections/v1/U1"),
    (CodeSecurity, "delete_scm_connection", {"uuid": "U1"}, f"{SCM}/connections/v1/U1"),
    (CodeSecurity, "trigger_scm_sync", {"uuid": "U1"}, f"{SCM}/connections/v1/U1/sync"),
    (CodeSecurity, "delete_scm_exclusion_rule", {"id": "I1"}, f"{SCM}/exclusions/v1/I1"),
    (CodeSecurity, "get_pull_job", {"pull_job_id": "P1"}, f"{SCM}/pulls/v1/P1"),
    (CodeSecurity, "list_scm_repository_branches", {"repository_id": "R1"}, f"{SCM}/repositories/v1/R1/branches"),
    (CodeSecurity, "create_pull_job", {"repository_id": "R1", "ref": "main"}, f"{SCM}/repositories/v1/R1/pulls"),
    (CustomStorage, "batch_get_objects", {"collection_name": "C1", "object_keys": ["K1"]},
     f"{COLLECTIONS}/C1/objects-batch"),
    (CustomStorage, "batch_get_objects_by_version",
     {"collection_name": "C1", "collection_version": "V1", "object_keys": ["K1"]},
     f"{COLLECTIONS}/C1/V1/objects-batch"),
    (FalconContainer, "handle_get_report_by_scan_id", {"uuid": "U1"}, "/reports/U1"),
]


@pytest.mark.parametrize("service_class, method, keywords, route", SERVICE_CLASS_CASES,
                         ids=[case[1] for case in SERVICE_CLASS_CASES])
def test_service_class_replaces_the_placeholder(sent, service_class, method, keywords, route):
    """The documented keyword must occupy its segment of the path."""
    getattr(service_class(access_token="testing"), method)(**keywords)
    assert len(sent) == 1
    assert sent[0]["url"].endswith(f".com{route}")


NAMED_ROUTES = {
    endpoint[0]: (endpoint[2], [name for _, name, _, _ in Formatter().parse(endpoint[2]) if name])
    for endpoint in api_endpoints if any(name for _, name, _, _ in Formatter().parse(endpoint[2]))
}


@pytest.mark.parametrize("operation", NAMED_ROUTES)
def test_uber_class_replaces_every_named_placeholder(sent, operation):
    """Covers each operation in the endpoint module, so a new one can't be left out."""
    route, names = NAMED_ROUTES[operation]
    values = {name: f"{name}-1" for name in names}
    # This operation takes the search ID as "id" or "search_id", and expects both to be present.
    extra = {"search_id": values["id"]} if operation == "GetSearchStatusV1" else {}
    APIHarnessV2(access_token="testing").command(operation, **values, **extra)
    assert len(sent) == 1
    assert sent[0]["url"].endswith(f".com{route.format(**values)}")
    assert not set(values) & set(sent[0]["params"] or {})


def test_path_id_stays_within_its_segment():
    """A named placeholder gets the same encoding as an unnamed one."""
    route = "https://api.example/scm-integration/entities/connections/v1/{uuid}/sync"
    built = functions.handle_path_variables({"path_id": "../{a}"}, route)
    assert built == "https://api.example/scm-integration/entities/connections/v1/..%2F%7Ba%7D/sync"
    with pytest.raises(PayloadValidationError):
        functions.handle_path_variables({"path_id": ".."}, route)
