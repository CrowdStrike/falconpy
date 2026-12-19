# test_certificate_based_exclusions.py
# This class tests the CertificateBasedExclusions service class

# import json
import os
import sys
import pytest

# Authentication via the test_authorization.py
from tests import test_authorization as Authorization

# Classes to test - manually imported from sibling folder
from falconpy import CertificateBasedExclusions
# Import our sibling src folder into the path
sys.path.append(os.path.abspath('src'))

auth = Authorization.TestAuthorization()
config = auth.getConfigObject()
falcon = CertificateBasedExclusions(auth_object=config)
AllowedResponses = [200, 201, 207, 400, 404, 429, 500]


class TestCertificateBasedExclusions:
    @pytest.mark.skipif(config.base_url == "https://api.laggar.gcw.crowdstrike.com",
                        reason="Unit testing unavailable on US-GOV-1"
                        )
    def test_all_code_paths(self):
        error_checks = True
        tests = {
            "get_exclusions": falcon.get_exclusions(ids="1234567"),
            "create_exclusions": falcon.create_exclusions(body={}),
            "create_exclusions": falcon.create_exclusions(certificate="something", subject="science_fiction"),
            "create_exclusions": falcon.create_exclusions(comment="something", host_groups="12345678,87654321"),
            "delete_exclusions": falcon.delete_exclusions(ids="1234567"),
            "update_exclusions": falcon.update_exclusions(body={}),
            "get_certificates": falcon.get_certificates(ids="1234567"),
            "query_certificates": falcon.query_certificates()
        }
        for key in tests:
            if tests[key]["status_code"] not in AllowedResponses:
                error_checks = False
            #   print(key)
            #   print(tests[key])
        assert error_checks


class TestCertificateBasedExclusionsBooleans:
    """Confirm a False applied_globally is sent in the exclusion payload."""

    @staticmethod
    def _capture(monkeypatch):
        """Intercept process_service_request, recording the body it receives."""
        import falconpy.certificate_based_exclusions as exclusions_mod

        captured = {}

        def fake_request(**kwargs):
            captured.update(kwargs)
            return {"status_code": 200, "body": {}, "headers": {}}

        monkeypatch.setattr(exclusions_mod, "process_service_request", fake_request)
        return captured

    def test_false_is_sent(self, monkeypatch):
        """applied_globally=False must reach the API instead of being dropped."""
        captured = self._capture(monkeypatch)
        falcon.create_exclusions(name="excl", applied_globally=False)
        assert captured["body"] == {"exclusions": [{"name": "excl", "applied_globally": False}]}

    def test_true_is_sent(self, monkeypatch):
        """applied_globally=True is still sent."""
        captured = self._capture(monkeypatch)
        falcon.create_exclusions(name="excl", applied_globally=True)
        assert captured["body"] == {"exclusions": [{"name": "excl", "applied_globally": True}]}

    def test_omitted_stays_omitted(self, monkeypatch):
        """applied_globally is not added when it is not passed, and empty strings are still dropped."""
        captured = self._capture(monkeypatch)
        falcon.create_exclusions(name="excl", comment="")
        assert captured["body"] == {"exclusions": [{"name": "excl"}]}
