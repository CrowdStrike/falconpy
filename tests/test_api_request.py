"""
test_api_request.py -  This class tests the APIRequest class
"""
import os
import sys
import logging
import pytest
import requests

# Authentication via the test_authorization.py
from tests import test_authorization as Authorization

# Import our sibling src folder into the path
sys.path.append(os.path.abspath('src'))
from falconpy import (
    LogFacility,
    APIRequest,
    APIError,
    RequestValidator,
    FalconInterface,
    InterfaceConfiguration,
    NoContentWarning,
    NonJsonContentWarning
    )
from falconpy._result._base_dictionary import UnsupportedPythonVersion
from falconpy._util._functions import (
    log_api_activity,
    log_api_payloads,
    perform_request,
    sanitize_dictionary,
    sanitize_proxy,
)

auth = Authorization.TestAuthorization()
config = auth.getConfigObject()

_OBJECT: APIRequest = None
_RATE_LIMITED: bool = False
not_supported = pytest.mark.skipif(
    sys.version_info.minor <= 7, reason="Experimental functionality unavailable in this version of Python."
)
experimental = pytest.mark.xfail
some_log = logging.basicConfig(level=logging.DEBUG)


class TestAPIRequest:
    """
    APIRequest Class test harness
    """

    @not_supported
    def test_falcon_interface_config_change(self):
        interface = FalconInterface(client_id="whatever", client_secret="whatever")
        interface_config = InterfaceConfiguration(base_url="https://someplace.shiny.com", proxy={"https": "https://my.proxy.com:8080"}, timeout=42, user_agent="agent-bob/1.2.3", ssl_verify=False)
        interface.config = interface_config
        assert bool(interface.base_url == "https://someplace.shiny.com")

    @not_supported
    def test_api_request_generic_object(self):
        global _OBJECT, _RATE_LIMITED
        log_facility = LogFacility()
        initializer = {
            "log_util": some_log,
            "debug_record_count": 150,
            "sanitize": True,
            "body_validator": {"Something": str},
            "body_required": ["Something"]
        }
        try:
            _ = APIRequest(endpoint="/somewhere/sunny/with/a/beach") # Throw away to test a generic
            _OBJECT = APIRequest(endpoint="/somewhere/out/there", initializer=initializer)
        except APIError as api_error:
            if api_error.code == 429:
                _RATE_LIMITED = True
                pytest.skip("Rate limited")
        assert bool(isinstance(_OBJECT, APIRequest))

    @not_supported
    def test_api_request_properties(self):
        global _OBJECT, _RATE_LIMITED
        valid = {"Nothing": str}
        valid_required = ["Nothing"]
        new_validator = RequestValidator(validator=valid, required=valid_required)
        _success = True
        try:
            _OBJECT.meta.debug_headers = {"TheseHeaders":"Are not real"}
            _OBJECT.meta.endpoint = "/somewhere/else/out/there"
            _OBJECT.meta.method = "POST"
            _OBJECT.payloads.body = {"some_key": "some_value"}
            _OBJECT.payloads.data = {"some_data_key": "some_data_value"}
            _OBJECT.payloads.params = {"some_param_key": "some_param_value"}
            _OBJECT.payloads.files = [("somefile.ext", ("MyFile", "FILEDATAGOESHERE", "application/octet-stream"))]
            _OBJECT.connection.proxy = {"https": "https://some.proxy.com:8088"}
            _OBJECT.connection.timeout = (30, 90)
            _OBJECT.connection.user_agent = "not-a-real-agent/1.2.3"
            _OBJECT.behavior.authenticating = False
            _OBJECT.behavior.container = True
            _OBJECT.behavior.expand_result = True
            _OBJECT.behavior.perform = True
            _OBJECT.request_log.debug_record_count = 200
            _OBJECT.request_log.sanitize_log = False
            _OBJECT.behavior.stream = True
            if _OBJECT.behavior.body_required[0] != "Something":
                _success = False
            if _OBJECT.behavior.body_validator["Something"] != str:
                _success = False
            _OBJECT.behavior.validator = new_validator
            if _OBJECT.behavior.body_required[0] != "Nothing":
                _success = False
            if _OBJECT.behavior.body_validator["Nothing"] != str:
                _success = False
            new_validator.required = ["Somewhere"]
            new_validator.validator = {"Somewhere": dict}
            _OBJECT.behavior.validator = new_validator
            if _OBJECT.behavior.body_required[0] != "Somewhere":
                _success = False
            if _OBJECT.behavior.body_validator["Somewhere"] != dict:
                _success = False
            if _OBJECT.meta.debug_headers["TheseHeaders"] != "Are not real":
                _success = False
            if _OBJECT.meta.endpoint != "/somewhere/else/out/there":
                _success = False
            if _OBJECT.meta.method != "POST":
                _success = False
            if _OBJECT.payloads.body["some_key"] != "some_value":
                _success = False
            if _OBJECT.payloads.data["some_data_key"] != "some_data_value":
                _success = False
            if _OBJECT.payloads.params["some_param_key"] != "some_param_value":
                _success = False
            if _OBJECT.payloads.files[0][1][0] != "MyFile":
                _success = False
            if _OBJECT.connection.proxy["https"] != "https://some.proxy.com:8088":
                _success = False
            if _OBJECT.connection.timeout[1] != 90:
                _success = False
            if _OBJECT.connection.user_agent != "not-a-real-agent/1.2.3":
                _success = False
            if _OBJECT.behavior.authenticating:
                _success = False
            if not _OBJECT.behavior.container:
                _success = False
            if not _OBJECT.behavior.expand_result:
                _success = False
            if not _OBJECT.behavior.perform:
                _success = False
            if _OBJECT.request_log.debug_record_count != 200:
                _success = False
            if _OBJECT.request_log.sanitize_log:
                _success = False
            if not _OBJECT.behavior.stream:
                _success = False
        except APIError as api_error:
            if api_error.code == 429:
                _RATE_LIMITED = True
                pytest.skip("Rate limited")
        assert _success


class TestLogApiCoverage:
    """Cover _util/_functions.py log_api_payloads and log_api_activity uncovered lines."""

    def _make_api_request(self, stream=False, sanitize=True):
        """Build an APIRequest with needed properties."""
        logger = logging.getLogger("test_log_api")
        logger.setLevel(logging.DEBUG)
        handler = logging.StreamHandler()
        logger.addHandler(handler)
        api = APIRequest("https://api.crowdstrike.com/test", {
            "method": "GET",
            "params": {"limit": 1},
            "body": {"test": "value"},
            "data": {},
            "verify": True,
            "stream": stream,
            "log_util": logger,
            "sanitize": sanitize,
            "debug_record_count": 100,
        })
        return api, logger, handler

    def test_log_api_payloads_with_stream(self):
        """Cover log_api_payloads when stream=True."""
        api, logger, handler = self._make_api_request(stream=True)
        log_api_payloads(api, {"Authorization": "Bearer test"})
        logger.removeHandler(handler)

    def test_log_api_activity_non_sanitized_json(self):
        """Cover log_api_activity with JSON content, sanitize=False."""
        api, logger, handler = self._make_api_request(sanitize=False)
        content = {"status_code": 200, "body": {"resources": []}}
        log_api_activity(content, "application/json", api)
        logger.removeHandler(handler)

    def test_log_api_activity_text_plain(self):
        """Cover log_api_activity with text/plain content type."""
        api, logger, handler = self._make_api_request()
        log_api_activity("plain text response", "text/plain", api)
        logger.removeHandler(handler)


class TestPerformRequestLogCoverage:
    """Cover _api_request/_request.py log_error and log_warning."""

    def test_perform_request_region_select_error_with_logging(self, monkeypatch):
        """Cover log_error with log_util."""
        import falconpy._util._functions as _funcs

        class _FakeResp:
            status_code = 200
            headers = {"Content-Type": "application/octet-stream", "X-Cs-Region": "us-1"}
            content = b""
            def json(self):
                return {}

        monkeypatch.setattr(_funcs.requests, "request", lambda *a, **kw: _FakeResp())
        logger = logging.getLogger("test_log_error")
        logger.setLevel(logging.DEBUG)
        handler = logging.StreamHandler()
        logger.addHandler(handler)
        result = perform_request(
            method="POST",
            endpoint="https://api.crowdstrike.com/oauth2/token",
            data={"client_id": "x", "client_secret": "y"},
            headers={},
            verify=True,
            authenticating=True,
            log_util=logger
        )
        logger.removeHandler(handler)
        assert isinstance(result, dict)

    def test_perform_request_ssl_disabled_warning_with_logging(self):
        """Cover log_warning with log_util."""
        logger = logging.getLogger("test_log_warning")
        logger.setLevel(logging.DEBUG)
        handler = logging.StreamHandler()
        logger.addHandler(handler)
        result = perform_request(
            method="GET",
            endpoint="https://api.crowdstrike.com/test",
            headers={},
            verify=False,
            log_util=logger,
            timeout=1
        )
        logger.removeHandler(handler)
        assert result is not None

    def test_perform_request_non_json_body_is_preserved(self, monkeypatch):
        """A non-JSON response body must be surfaced, not discarded [Issue 1498]."""
        import falconpy._util._functions as _funcs

        diagnostic = (
            "A bare string can't start with a slash '/'. "
            "(Error: BareStringStartsWithSlash)"
        )

        class _FakeResp:
            status_code = 400
            headers = {"Content-Type": "text/plain; charset=UTF-8"}
            content = diagnostic.encode("utf-8")
            text = diagnostic

            def json(self):
                raise ValueError("not json")

        monkeypatch.setattr(_funcs.requests, "request", lambda *a, **kw: _FakeResp())
        result = perform_request(
            method="GET",
            endpoint="https://api.crowdstrike.com/humio/api/v1/repositories/x/query",
            headers={},
            verify=True
        )
        assert result["status_code"] == 400
        assert result["body"]["errors"][0]["message"] == diagnostic

    def test_perform_request_empty_body_still_reports_no_content(self, monkeypatch):
        """An empty body must keep the original NoContentWarning behavior."""
        import falconpy._util._functions as _funcs

        class _FakeResp:
            status_code = 400
            headers = {"Content-Type": "text/plain; charset=UTF-8"}
            content = b""
            text = ""

            def json(self):
                raise ValueError("not json")

        monkeypatch.setattr(_funcs.requests, "request", lambda *a, **kw: _FakeResp())
        result = perform_request(
            method="GET",
            endpoint="https://api.crowdstrike.com/humio/api/v1/repositories/x/query",
            headers={},
            verify=True
        )
        assert result["body"]["errors"][0]["message"] == (
            "No content was received for this request."
        )

    @staticmethod
    def _json_labelled_response(content: bytes, charset: str = None):
        """Build a response whose header claims JSON, with the given raw bytes and declared charset."""
        response = requests.Response()
        response.status_code = 502
        response.headers["Content-Type"] = f"application/json; charset={charset}" if charset else "application/json"
        # The HTTP adapter sets this from the Content-Type header; a hand-built Response does not.
        response.encoding = charset
        response._content = content
        return response

    def test_malformed_json_with_non_ascii_is_surfaced(self, monkeypatch):
        """Malformed JSON with non-ASCII bytes takes the non-JSON path, not an ascii codec error [Issue 1298]."""
        import falconpy._util._functions as _funcs

        raw = '{"resources": [{"name": "Ángel"'
        response = self._json_labelled_response(raw.encode("utf-8"))
        monkeypatch.setattr(_funcs.requests, "request", lambda *a, **kw: response)
        result = perform_request(method="GET", endpoint="https://api.crowdstrike.com/x", headers={}, verify=True)
        assert result["status_code"] == 502
        assert result["body"]["errors"][0]["message"] == raw

    def test_json_fallback_decodes_utf8(self, monkeypatch):
        """Valid UTF-8 JSON that resp.json() cannot read is still parsed by the fallback [Issue 1298]."""
        import falconpy._util._functions as _funcs

        response = self._json_labelled_response('{"resources": [{"name": "Ángel"}]}'.encode("utf-8"),
                                                charset="utf-32")
        monkeypatch.setattr(_funcs.requests, "request", lambda *a, **kw: response)
        result = perform_request(method="GET", endpoint="https://api.crowdstrike.com/x", headers={}, verify=True)
        assert result["body"]["resources"] == [{"name": "Ángel"}]

    def test_non_utf8_json_bytes_do_not_raise_a_codec_error(self, monkeypatch):
        """Bytes that are not UTF-8 must not surface as a codec error [Issue 1298]."""
        import falconpy._util._functions as _funcs

        response = self._json_labelled_response('{"resources": [{"name": "Ángel"'.encode("latin-1"))
        monkeypatch.setattr(_funcs.requests, "request", lambda *a, **kw: response)
        result = perform_request(method="GET", endpoint="https://api.crowdstrike.com/x", headers={}, verify=True)
        assert result["status_code"] == 502
        assert "codec" not in result["body"]["errors"][0]["message"]

    def test_non_json_content_warning_retains_body(self):
        """The warning must retain the raw body and remain a NoContentWarning."""
        diagnostic = "Unexpected '$'. (Error: UnexpectedToken)"
        warning = NonJsonContentWarning(code=400, headers={"X": "1"}, body=diagnostic)
        assert isinstance(warning, NoContentWarning)
        assert warning.body == diagnostic
        assert warning.result["status_code"] == 400
        assert warning.result["body"]["errors"][0]["message"] == diagnostic


class TestSanitizeDictionary:
    """Cover _util/_functions.py sanitize_dictionary redaction and truncation."""

    def test_resources_list_is_truncated_to_record_max(self):
        """A resources list must be trimmed to the requested record maximum."""
        dirty = {"body": {"resources": [f"record{idx}" for idx in range(10)]}}
        cleaned = sanitize_dictionary(dirty, record_max=3)
        assert cleaned["body"]["resources"] == ["record0", "record1", "record2"]

    def test_resources_list_keeps_at_least_one_record(self):
        """A record maximum below one must still retain a single record."""
        dirty = {"body": {"resources": ["only", "extra"]}}
        cleaned = sanitize_dictionary(dirty, record_max=0)
        assert cleaned["body"]["resources"] == ["only"]

    def test_non_list_resources_are_left_alone(self):
        """Resources that are not a list must not be truncated."""
        dirty = {"body": {"resources": {"key": "value"}}}
        cleaned = sanitize_dictionary(dirty, record_max=1)
        assert cleaned["body"]["resources"] == {"key": "value"}

    def test_empty_resources_list_is_left_alone(self):
        """An empty resources list must be returned untouched."""
        cleaned = sanitize_dictionary({"body": {"resources": []}}, record_max=1)
        assert cleaned["body"]["resources"] == []

    def test_credentials_and_authorization_are_redacted(self):
        """Confidential keys must be redacted at the top level and within the body."""
        dirty = {
            "client_id": "real_id",
            "client_secret": "real_secret",
            "Authorization": "Bearer real_token",
            "body": {"access_token": "real_token", "resources": ["kept"]},
        }
        cleaned = sanitize_dictionary(dirty, record_max=5)
        assert cleaned["client_id"] == "REDACTED"
        assert cleaned["client_secret"] == "REDACTED"
        assert cleaned["Authorization"] == "Bearer REDACTED"
        assert cleaned["body"]["access_token"] == "REDACTED"
        assert cleaned["body"]["resources"] == ["kept"]

    def test_non_dictionary_input_is_returned_unchanged(self):
        """A non-dictionary argument must pass straight through."""
        assert sanitize_dictionary("plain string") == "plain string"

    def test_nested_secrets_are_redacted(self):
        """Secret values must be redacted at any depth of the payload."""
        dirty = {
            "resources": [{"client_email": "a@b.c", "private_key": "real_key", "private_key_id": "kid"}],
            "credentials": {"details": {"Password": "real_password", "webhook_secret": b"real_secret"}},
            "body": {"resources": [{"client_secret": "real_secret", "reset_password": True}]},
        }
        cleaned = sanitize_dictionary(dirty, record_max=5)
        assert cleaned["resources"][0]["private_key"] == "REDACTED"
        assert cleaned["resources"][0]["private_key_id"] == "kid"
        assert cleaned["resources"][0]["client_email"] == "a@b.c"
        assert cleaned["credentials"]["details"]["Password"] == "REDACTED"
        assert cleaned["credentials"]["details"]["webhook_secret"] == "REDACTED"
        assert cleaned["body"]["resources"][0]["client_secret"] == "REDACTED"
        assert cleaned["body"]["resources"][0]["reset_password"] is True


class TestSanitizeProxy:
    """Cover _util/_functions.py sanitize_proxy credential removal."""

    def test_credentials_are_removed_from_proxy_urls(self):
        """User name and password must not survive in a logged proxy URL."""
        cleaned = sanitize_proxy({
            "https": "http://user:real_password@proxy.example:8080/path",
            "http": "user:p@ss@proxy.example:3128",
        })
        assert cleaned["https"] == "http://REDACTED@proxy.example:8080/path"
        assert cleaned["http"] == "REDACTED@proxy.example:3128"

    def test_proxy_urls_without_credentials_are_unchanged(self):
        """A proxy URL without credentials, or with an @ in its path, is left as is."""
        proxy = {"https": "http://proxy.example:8080", "http": "http://proxy.example/a@b"}
        assert sanitize_proxy(proxy) == proxy

    def test_original_proxy_dictionary_is_not_modified(self):
        """The dictionary used for requests must keep its credentials."""
        proxy = {"https": "http://user:real_password@proxy.example:8080"}
        sanitize_proxy(proxy)
        assert proxy["https"] == "http://user:real_password@proxy.example:8080"

    def test_non_dictionary_input_is_returned_unchanged(self):
        """A missing proxy setting must pass straight through."""
        assert sanitize_proxy(None) is None
