"""Tests for redirects returned by NGSIEM lookup downloads."""
import pytest
import requests

from falconpy import NGSIEM
from falconpy._error import APIError
from falconpy._util._functions import calc_content_return
import falconpy._util._functions as functions


def response(status, content=b"redirect page"):
    result = requests.Response()
    result.status_code = status
    result.headers["Content-Type"] = "text/html"
    result.headers["Location"] = "https://storage.example/lookup?signature=private"
    result._content = content
    return result


@pytest.mark.parametrize("status", [301, 302, 303, 307, 308])
@pytest.mark.parametrize("method,arguments", [
    ("get_file", {"repository": "search-all", "filename": "lookup.csv"}),
    ("get_file_from_package", {
        "repository": "search-all", "filename": "lookup.csv", "package": "package"
    }),
    ("get_file_from_package_with_namespace", {
        "repository": "search-all", "filename": "lookup.csv",
        "package": "package", "namespace": "namespace"
    }),
])
def test_lookup_redirect_is_reported(monkeypatch, status, method, arguments):
    calls = []

    def request(*args, **kwargs):
        calls.append(kwargs)
        return response(status)

    monkeypatch.setattr(functions.requests, "request", request)
    result = getattr(NGSIEM(access_token="test"), method)(**arguments)

    assert result["status_code"] == status
    assert result["body"]["errors"][0]["code"] == status
    assert "redirect" in result["body"]["errors"][0]["message"]
    assert "signature" not in result["body"]["errors"][0]["message"]
    assert "signature=private" not in str(result)
    assert len(calls) == 1
    assert calls[0]["allow_redirects"] is False


def test_lookup_stream_returns_original_response(monkeypatch):
    original = response(302)
    monkeypatch.setattr(functions.requests, "request", lambda *args, **kwargs: original)
    result = NGSIEM(access_token="test").get_file(
        repository="search-all", filename="lookup.csv", stream=True
    )
    assert result is original


def test_lookup_redirect_raises_in_pythonic_mode(monkeypatch):
    monkeypatch.setattr(functions.requests, "request", lambda *args, **kwargs: response(302))
    with pytest.raises(APIError) as error:
        NGSIEM(access_token="test").get_file(
            repository="search-all", filename="lookup.csv", pythonic=True
        )
    assert error.value.code == 302
    assert "signature" not in error.value.message


def test_lookup_redirect_with_expanded_result(monkeypatch):
    monkeypatch.setattr(functions.requests, "request", lambda *args, **kwargs: response(302))
    result = NGSIEM(access_token="test").get_file(
        repository="search-all", filename="lookup.csv", expand_result=True
    )
    assert result[0] == 302
    assert "redirect" in str(result[2])


def test_redirect_without_location_or_logger():
    original = response(302)
    del original.headers["Location"]
    result, _ = calc_content_return(original, False, False, None, False, "GET", reject_redirects=True)
    assert result["status_code"] == 302
    assert result["body"]["errors"][0]["code"] == 302


def test_lookup_download_still_returns_bytes(monkeypatch):
    original = response(200, b"column,value\n")
    original.headers["Content-Type"] = "text/csv"
    monkeypatch.setattr(functions.requests, "request", lambda *args, **kwargs: original)
    result = NGSIEM(access_token="test").get_file(repository="search-all", filename="lookup.csv")
    assert result == b"column,value\n"


def test_redirect_behavior_is_opt_in():
    result, content_type = calc_content_return(response(302), False, False, None, False, "GET")
    assert result == b"redirect page"
    assert content_type == "text/html"
