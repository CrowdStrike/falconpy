"""CrowdStrike Falcon SaasSecurity API interface class.

 _______                        __ _______ __        __ __
|   _   .----.-----.--.--.--.--|  |   _   |  |_.----|__|  |--.-----.
|.  1___|   _|  _  |  |  |  |  _  |   1___|   _|   _|  |    <|  -__|
|.  |___|__| |_____|________|_____|____   |____|__| |__|__|__|_____|
|:  1   |                         |:  1   |
|::.. . |   CROWDSTRIKE FALCON    |::.. . |    FalconPy
`-------'                         `-------'

OAuth2 API - Customer SDK

This is free and unencumbered software released into the public domain.

Anyone is free to copy, modify, publish, use, compile, sell, or
distribute this software, either in source code form or as a compiled
binary, for any purpose, commercial or non-commercial, and by any
means.

In jurisdictions that recognize copyright laws, the author or authors
of this software dedicate any and all copyright interest in the
software to the public domain. We make this dedication for the benefit
of the public at large and to the detriment of our heirs and
successors. We intend this dedication to be an overt act of
relinquishment in perpetuity of all present and future rights to this
software under copyright law.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR
OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE,
ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
OTHER DEALINGS IN THE SOFTWARE.

For more information, please refer to <https://unlicense.org>
"""
# pylint: disable=C0302,R0904
from typing import Dict, Union
from ._util import force_default, process_service_request, handle_single_argument
from ._payload import (
    create_app_journal_comment_payload,
    create_check_journal_comment_payload,
    create_user_journal_comment_payload,
    restore_affected_entity_payload,
    set_check_param_payload,
    set_check_impact_payload,
    create_discovered_vendor_journal_comment_v3_payload,
    save_integration_v3_payload,
    update_discovered_vendor_relevance_payload,
    )
from ._result import Result
from ._service_class import ServiceClass
from ._endpoint._saas_security import _saas_security_endpoints as Endpoints


class SaasSecurity(ServiceClass):
    """The only requirement to instantiate an instance of this class is one of the following.

    - a valid client_id and client_secret provided as keywords.
    - a credential dictionary with client_id and client_secret containing valid API credentials
      {
          "client_id": "CLIENT_ID_HERE",
          "client_secret": "CLIENT_SECRET_HERE"
      }
    - a previously-authenticated instance of the authentication service class (oauth2.py)
    - a valid token provided by the authentication service class (oauth2.py)
    """

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_metrics(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Metrics.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetMetricsV3

        Keyword arguments
        -----------------
        status : str
            Exposure status. String.
            Available values:
              Can't Run           Dismissed
              Failed              NA
              Not Available       Passed
              Pending             Stale
              Can't Run   Stale
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        integration_id : str
            Comma separated list of integration IDs.
        impact : str
            Impact. String.
            Available values:
              1   2   3
        compliance : bool
            Compliance.
        check_type : str
            Check Type. String.
            Available values:
              Falcon Shield Security Check    apps
              assets                          custom
              devices                         permissions
              shadow_vendors                  users
        check_tags : str
            Comma separated list of check tags names or ids.
        business_owner : str
            Business owner email of the integration the check belongs to.
        org_domain : str
            Org domain of the integration the check belongs to.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetMetricsV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_alerts(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Alert by ID or GET Alerts.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetAlertsV3

        Keyword arguments
        -----------------
        id : str
            Alert ID.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        last_id : str
            The last id of the alert you want to get.
        type : str
            The type of alert you want to get. String.
            Available values:
                check_degraded         configuration_drift
                integration_failure    threat
        integration_id : str
            Comma separated list of integration ID's of the alert you want to get.
        from_date : str
            The start date of the alert you want to get (in YYYY-MM-DD format)
        to_date : str
            The end date of the alert you want to get (in YYYY-MM-DD format)
        ascending : bool
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetAlertsV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_application_users(self: object,
                              *args,
                              parameters: dict = None,
                              **kwargs
                              ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Application Users.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetAppInventoryUsers

        Keyword arguments
        -----------------
        item_id : str
            Item ID in format: 'integration_id|||app_id' (item_id)
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'item_id'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetAppInventoryUsers",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "item_id")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_application_inventory(self: object,
                                  parameters: dict = None,
                                  **kwargs
                                  ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Applications Inventory.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetAppInventory

        Keyword arguments
        -----------------
        type : str
            Comma separated list of app types.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        status : str
            Comma separated list of application statuses. String.
            Available values:
              approved        in review
              rejected        unclassified
        access_level : str
            Comma separated list of access levels.
        scopes : str
            Comma separated list of scopes.
        users : str
            Users. Format: 'is equal value' or 'contains value' or 'value' (implies 'is equal value')
        groups : str
            Comma separated list of groups.
        last_activity : str
            Last activity was within or was not within the last 'value' days. String.
            Format: 'was value' or 'was not value' or 'value' (implies 'was value'). 'value' is an.
        integration_id : str
            Comma separated list of integration IDs.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetAppInventory",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_security_check(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Security Check Affected.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetSecurityCheckAffectedV3

        Keyword arguments
        -----------------
        id : str
            Security Check ID.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetSecurityCheckAffectedV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def dismiss_affected_entity(self: object,
                                body: dict = None,
                                parameters: dict = None,
                                **kwargs
                                ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Dismiss Affected Entity.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/DismissAffectedEntityV3

        Keyword arguments
        -----------------
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "entities": "string",
                    "reason": "string"
                }
        entities : str
            Entities.
        reason : str
            Reason for dismiss.
        id : str
            Security Check ID.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            keys = ["entities", "reason"]
            for key in keys:
                if kwargs.get(key, None) is not None:
                    body[key] = kwargs.get(key, None)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="DismissAffectedEntityV3",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def dismiss_security_check(self: object,
                               body: dict = None,
                               parameters: dict = None,
                               **kwargs
                               ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Dismiss Security Check by ID.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/DismissSecurityCheckV3

        Keyword arguments
        -----------------
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "reason": "string"
                }
        reason : str
            The reason for dismissal.
        id : str
            Security Check ID.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            if kwargs.get("reason", None) is not None:
                body["reason"] = kwargs.get("reason", None)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="DismissSecurityCheckV3",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_security_checks(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Security Check by ID or GET List Security Checks.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetSecurityChecksV3

        Keyword arguments
        -----------------
        id : str
            Security Check ID.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        status : str
            Exposure status. String.
            Available values:
              Can't Run           Dismissed
              Failed              NA
              Not Available       Passed
              Pending             Stale
              Can't Run       Stale
        integration_id : str
            Comma separated list of integration IDs.
        impact : str
            Impact. String.
            Available values:
              Low     Medium     High
        compliance : bool
            Compliance.
        check_type : str
            Check Type. String.
            Available values:
              Falcon Shield Security Check    apps
              assets                          custom
              devices                         permissions
              shadow_vendors                  users
        check_tags : str
            Comma separated list of check tags names or ids.
        business_owner : str
            Business owner email of the integration the check belongs to.
        org_domain : str
            Org domain of the integration the check belongs to.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetSecurityChecksV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_security_check_compliance(self: object,
                                      *args,
                                      parameters: dict = None,
                                      **kwargs
                                      ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Compliance.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetSecurityCheckComplianceV3

        Keyword arguments
        -----------------
        id : str
            Security Check ID.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'id'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetSecurityCheckComplianceV3",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "id")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def complete_integration_upload(self: object,
                                    *args,
                                    parameters: dict = None,
                                    **kwargs
                                    ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Data Upload Transaction Completion.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/IntegrationBuilderEndTransactionV3

        Keyword arguments
        -----------------
        id : str
            Integration ID.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'id'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="IntegrationBuilderEndTransactionV3",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "id")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def reset_integration_builder(self: object,
                                  *args,
                                  parameters: dict = None,
                                  **kwargs
                                  ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Reset.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/IntegrationBuilderResetV3

        Keyword arguments
        -----------------
        id : str
            Integration ID.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'id'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="IntegrationBuilderResetV3",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "id")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_integration_builder_status(self: object,
                                       *args,
                                       parameters: dict = None,
                                       **kwargs
                                       ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Status.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/IntegrationBuilderGetStatusV3

        Keyword arguments
        -----------------
        id : str
            Integration ID.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'id'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="IntegrationBuilderGetStatusV3",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "id")
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def upload_integration_builder(self: object,
                                   body: dict = None,
                                   parameters: dict = None,
                                   **kwargs
                                   ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Upload.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/IntegrationBuilderUploadV3

        Keyword arguments
        -----------------
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "data": "string"
                }
        data : str
        id : str
            Integration ID.
        source_id : str
            Source ID.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            if kwargs.get("data", None) is not None:
                body["data"] = kwargs.get("data", None)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="IntegrationBuilderUploadV3",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_asset_inventory(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Data Inventory.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetAssetInventoryV3

        Keyword arguments
        -----------------
        integration_id : str
            Comma separated list of integration IDs.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        resource_type : str
            Comma separated list of resource types.
        access_level : str
            Comma separated list of access levels.
        last_accessed : str
            Last accessed date was within or was not within the last 'value' days. String.
            Format: 'was value' or 'was not value' or 'value' (implies 'was value'). 'value' is an.
        last_modified : str
            Last modified date was within or was not within the last 'value' days. String.
            Format: 'was value' or 'was not value' or 'value' (implies 'was value'). 'value' is an.
        resource_name : str
            Resource name contains 'value' (case insensitive)
        password_protected : bool
            Password protected.
        resource_owner : str
            Resource owner contains 'value' (case insensitive)
        resource_owner_enabled : bool
            Resource owner enabled.
        unmanaged_domain : str
            Comma separated list of unmanaged domains.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetAssetInventoryV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_device_inventory(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Device Inventory.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetDeviceInventoryV3

        Keyword arguments
        -----------------
        integration_id : str
            Comma separated integration ID's.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        email : str
            Email.
        privileged_only : bool
            Privileged Only.
        unassociated_devices : bool
            Unassociated Devices.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetDeviceInventoryV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_integrations(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Integrations.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetIntegrationsV3

        Keyword arguments
        -----------------
        saas_id : str
            Comma separated SaaS ID's.
        integration_id : str
            Comma separated integration ID's. Also matches the parent of a multi-instance integration (as returned by POST
            create), which the unfiltered list does not show.
        saas_name : str
            SaaS names. Comma separated or repeated param, case insensitive, matches any.
        alias : str
            Integration aliases. Comma separated or repeated param, case insensitive, matches any.
        business_owners : str
            Business owner names or emails. Comma separated or repeated param, case insensitive, matches any.
        org_domain : str
            Organization domains. Comma separated or repeated param, case insensitive, matches any. organization_domain is an
            alias.
        status : str
            Integration status: succeeded, partial, failed. Comma separated.
        enabled : bool
            Enabled.
        is_beta : bool
            SaaS is in beta.
        last_run : str
            Last run was or was not within the last 'value' days. Format: 'was value' or 'was not value' or 'value' (implies
            'was value'). 'was not' includes never run.
        integration_progress : str
            Integration progress (0-100). Format: 'less than value', 'greater than value', 'is equal to value' or 'value'
            (implies 'is equal to value').
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetIntegrationsV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_activity_monitor(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Activity Monitor.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetActivityMonitorV3

        Keyword arguments
        -----------------
        integration_id : str
            Integration ID.
        actor : str
            Actor.
        category : str
            Comma separated list of categories.
        projection : str
            Comma separated list of projections.
        from_date : str
            From Date.
        to_date : str
            To Date.
        limit : int
            Max number of logs to fetch.
        skip : int
            Number of logs to skip.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetActivityMonitorV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_supported_saas(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Supported SaaS.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetSupportedSaasV3

        Keyword arguments
        -----------------
        id : str
            SaaS ID.
        include_schema : bool
            Include creation_schema: credential flags ('require', 'show' or '' = not offered), extra fields, and
            additional_steps that can only be completed in the Falcon UI.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetSupportedSaasV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_system_logs(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET System Logs.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetSystemLogsV3

        Keyword arguments
        -----------------
        from_date : str
            From Date (in YYYY-MM-DD format)
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        to_date : str
            To Date (in YYYY-MM-DD format)
        total_count : bool
            Fetch Total Count?
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetSystemLogsV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_system_users(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET System Users.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetSystemUsersV3

        Keyword arguments
        -----------------
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetSystemUsersV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_user_inventory(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET User Inventory.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetUserInventoryV3

        Keyword arguments
        -----------------
        integration_id : str
            Comma separated integration ID's.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        email : str
            Email.
        privileged_only : bool
            Privileged Only.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetUserInventoryV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def connect_check_tag(self: object,
                          parameters: dict = None,
                          **kwargs
                          ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Connect a Check Tag to a Security Check.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/ConnectCheckTagV3

        Keyword arguments
        -----------------
        id : str
            Security Check ID.
        tag_id : str
            Check Tag ID.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ConnectCheckTagV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_app_journal_comment(self: object,
                                   body: dict = None,
                                   **kwargs
                                   ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST App Journal Comment.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/CreateAppJournalCommentV3

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "id": [
                        "string"
                    ],
                    "note": "string"
                }
        id : list
            One or more item identifiers to append the comment to (up to 50)
        note : str
            Comment content.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = create_app_journal_comment_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="CreateAppJournalCommentV3",
            body=body
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_check_journal_comment(self: object,
                                     body: dict = None,
                                     **kwargs
                                     ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Security Check Journal Comment.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/CreateCheckJournalCommentV3

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "id": [
                        "string"
                    ],
                    "note": "string"
                }
        id : list
            One or more item identifiers to append the comment to (up to 50)
        note : str
            Comment content.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = create_check_journal_comment_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="CreateCheckJournalCommentV3",
            body=body
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_user_journal_comment(self: object,
                                    body: dict = None,
                                    **kwargs
                                    ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST User Journal Comment.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/CreateUserJournalCommentV3

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "id": [
                        "string"
                    ],
                    "note": "string"
                }
        id : list
            One or more item identifiers to append the comment to (up to 50)
        note : str
            Comment content.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = create_user_journal_comment_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="CreateUserJournalCommentV3",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def disconnect_check_tag(self: object,
                             parameters: dict = None,
                             **kwargs
                             ) -> Union[Dict[str, Union[int, dict]], Result]:
        """DELETE Disconnect a Check Tag from a Security Check.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/DisconnectCheckTagV3

        Keyword arguments
        -----------------
        id : str
            Security Check ID.
        tag_id : str
            Check Tag ID.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="DisconnectCheckTagV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_ai_agent_details(self: object,
                             *args,
                             parameters: dict = None,
                             **kwargs
                             ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET AI Agent Details.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetAiAgentDetails

        Keyword arguments
        -----------------
        id : str or list[str]
            Agent item ID in format: 'agent_id|||integration_id' (id)
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'id'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetAiAgentDetails",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "id")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_ai_agents_inventory(self: object,
                                parameters: dict = None,
                                **kwargs
                                ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET AI Agents Inventory.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetAiAgentsInventory

        Keyword arguments
        -----------------
        name : str
            Agent name (partial match)
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        integration_id : str
            Comma separated list of integration IDs.
        access : str
            Filter by access value (exact match)
        agent_owner : str
            Filter by agent owner email (partial match)
        tool_type : str
            Filter by a single tool type contained in the agent's tool types.
        knowledge_source : str
            Filter by a single knowledge source contained in the agent's knowledge sources.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetAiAgentsInventory",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_app_journal(self: object,
                        parameters: dict = None,
                        **kwargs
                        ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET App Journal.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetAppJournalV3

        Keyword arguments
        -----------------
        id : str
            App item identity (app_item_id, format 'app_id|||integration_id')
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        author : str
            Filter by entry author: a full or partial creator name, a creator email address, or an API client id.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetAppJournalV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_check_journal(self: object,
                          parameters: dict = None,
                          **kwargs
                          ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Security Check Journal.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetCheckJournalV3

        Keyword arguments
        -----------------
        id : str
            Security Check ID.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        author : str
            Filter by entry author: a full or partial creator name, a creator email address, or an API client id.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetCheckJournalV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_check_params(self: object,
                         *args,
                         parameters: dict = None,
                         **kwargs
                         ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET List Security Check Params.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetCheckParamsV3

        Keyword arguments
        -----------------
        id : str or list[str]
            Security Check ID.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'id'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetCheckParamsV3",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "id")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_check_tags(self: object,
                       parameters: dict = None,
                       **kwargs
                       ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET List Check Tags.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetCheckTagsV3

        Keyword arguments
        -----------------
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetCheckTagsV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_user_journal(self: object,
                         parameters: dict = None,
                         **kwargs
                         ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET User Journal.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetUserJournalV3

        Keyword arguments
        -----------------
        id : str
            User item identity (email / login name)
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        author : str
            Filter by entry author: a full or partial creator name, a creator email address, or an API client id.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetUserJournalV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def restore_affected_entity(self: object,
                                body: dict = None,
                                parameters: dict = None,
                                **kwargs
                                ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Restore Affected Entity.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/RestoreAffectedEntityV3

        Keyword arguments
        -----------------
        id : str
            Security Check ID.
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "entities": "string"
                }
        entities : str
            Comma separated list of currently dismissed entity names to restore.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = restore_affected_entity_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="RestoreAffectedEntityV3",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def restore_security_check(self: object,
                               body: dict = None,
                               parameters: dict = None,
                               **kwargs
                               ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Restore Security Check by ID.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/RestoreSecurityCheckV3

        Keyword arguments
        -----------------
        id : str
            Security Check ID.
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {}
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="RestoreSecurityCheckV3",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def set_check_param(self: object,
                        body: dict = None,
                        parameters: dict = None,
                        **kwargs
                        ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Set a Security Check Param.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/SetCheckParamV3

        Keyword arguments
        -----------------
        id : str
            Security Check ID.
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "all_future_instances": true,
                    "param_name": "string",
                    "reason": "string",
                    "value": "string"
                }
        all_future_instances : bool
            Also apply this value to future instances of the same SaaS.
        param_name : str
            Name of the param to set, as returned by the GET.
        reason : str
            Why the param was changed. Recorded on the check's timeline.
        value : str
            The new value. Must match the param's param_type, and for a range or enum param must be within its
            param_selection_options.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = set_check_param_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="SetCheckParamV3",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_security_check_change_log(self: object,
                                      parameters: dict = None,
                                      **kwargs
                                      ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Security Check Change Log.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetSecurityCheckChangeLogV3

        Keyword arguments
        -----------------
        action : str
            Actions to filter by, comma separated (e.g. renamed,impact_changed)
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        app : str
            Supported integration (app) ids to filter by, comma separated.
        check_id : str
            Security check id - stable across a rename, so it returns the whole history.
        from_date : str
            From Date (in YYYY-MM-DD format)
        to_date : str
            To Date (in YYYY-MM-DD format)
        total_count : bool
            Fetch Total Count?
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetSecurityCheckChangeLogV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def set_check_impact(self: object,
                         body: dict = None,
                         parameters: dict = None,
                         **kwargs
                         ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Set a Security Check Impact.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/SetCheckImpactV3

        Keyword arguments
        -----------------
        id : str
            Security Check ID.
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "all_future_instances": true,
                    "impact": "string",
                    "reason": "string"
                }
        all_future_instances : bool
            Also apply this impact to future instances of the same SaaS.
        impact : str
            The new impact.
        reason : str
            Why the impact was changed. Recorded on the check's timeline.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = set_check_impact_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="SetCheckImpactV3",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_discovered_vendor_journal_comment_v3(self: object,
                                                    body: dict = None,
                                                    **kwargs
                                                    ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Discovered Vendor Journal Comment.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/CreateDiscoveredVendorJournalCommentV3

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "id": [
                        "string"
                    ],
                    "note": "string"
                }
        id : list
            One or more item identifiers to append the comment to (up to 50)
        note : str
            Comment content.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = create_discovered_vendor_journal_comment_v3_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="CreateDiscoveredVendorJournalCommentV3",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_discovered_instances(self: object,
                                 parameters: dict = None,
                                 **kwargs
                                 ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Discovered Vendor Instances.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetDiscoveredInstances

        Keyword arguments
        -----------------
        primary_domain : str
            Vendor primary domain (exact match), e.g. salesforce.com.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        name : str
            Instance name contains 'value' (case insensitive). Only matching instances are returned, and domains without
            any are omitted.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetDiscoveredInstances",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_discovered_vendor_devices(self: object,
                                      parameters: dict = None,
                                      **kwargs
                                      ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Discovered Vendor Devices.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetDiscoveredVendorDevices

        Keyword arguments
        -----------------
        primary_domain : str
            Vendor primary domain (exact match), e.g. salesforce.com.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        domain : str
            One of the vendor's domains (exact match), e.g. force.com. Defaults to all of them.
        instances : str
            Comma separated list of instance names (exact match), under domain when given, otherwise under any of the
            vendor's domains.
        department : str
            Department of the device's user (exact match)
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetDiscoveredVendorDevices",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_discovered_vendor_journal_v3(self: object,
                                         parameters: dict = None,
                                         **kwargs
                                         ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Discovered Vendor Journal.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetDiscoveredVendorJournalV3

        Keyword arguments
        -----------------
        id : str
            Discovered vendor primary domain, e.g. salesforce.com.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        author : str
            Filter by entry author: a full or partial creator name, a creator email address, or an API client id.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetDiscoveredVendorJournalV3",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_discovered_vendors(self: object,
                               parameters: dict = None,
                               **kwargs
                               ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Discovered Vendors.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetDiscoveredVendors

        Keyword arguments
        -----------------
        primary_domain : str
            Vendor primary domain (exact match), e.g. salesforce.com.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        vendor_name : str
            Vendor name contains 'value' (case insensitive)
        relevance : str
            Vendor relevance. Filters on the last consolidated relevance, so a relevance modified just now may take
            effect in the filter only after the next inventory refresh. Available values: high, medium, low, none.
        category : str
            Comma separated list of categories (exact match), matching vendors having any of them.
        include_departments : bool
            Include the departments of the vendor's users in the response.
        department : str
            Department (exact match) of the vendor's users.
        login_indicator : bool
            Whether login activity to the vendor was observed.
        has_oauth_apps : bool
            Whether the vendor has OAuth apps.
        has_signin_apps : bool
            Whether the vendor has sign-in apps.
        last_seen : str
            ISO 8601 datetime. Returns vendors last seen at or after it. Last seen is recorded per day.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetDiscoveredVendors",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_vendor_details(self: object,
                           parameters: dict = None,
                           **kwargs
                           ) -> Union[Dict[str, Union[int, dict]], Result]:
        """GET Vendor Details.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/GetVendorDetails

        Keyword arguments
        -----------------
        primary_domain : str
            Vendor primary domain (exact match), e.g. slack.com.
        limit : int
            The maximum number of objects to return.
        offset : int
            The starting index of the results.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="GetVendorDetails",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def save_integration_v3(self: object,
                            body: dict = None,
                            **kwargs
                            ) -> Union[Dict[str, Union[int, dict]], Result]:
        """POST Update or Create an Integration.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/SaveIntegrationV3

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "alias": "string",
                    "api_token": "string",
                    "business_owners": [
                        {
                            "email": "string",
                            "name": "string"
                        }
                    ],
                    "enabled": true,
                    "extra_fields": "string",
                    "id": "string",
                    "org_domains": [
                        "string"
                    ],
                    "password": "string",
                    "saas_id": "string",
                    "username": "string"
                }
        alias : str
            Create only: integration alias.
        api_token : str
            Create only.
        business_owners : list
            Replaces the current list. Each owner is {name, email} or a single string (an email when it contains @)
        enabled : bool
            Create only. Default true.
        extra_fields : dict
            Create only: values keyed by the extra field `name` from the creation schema.
        id : str
            Integration ID. Omit to create.
        org_domains : list
            Replaces the current list. `organization_domain` is an alias; if both are sent they are merged.
        password : str
            Create only.
        saas_id : str
            Create only: SaaS ID.
        username : str
            Create only.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = save_integration_v3_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="SaveIntegrationV3",
            body=body
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def update_discovered_vendor_relevance(self: object,
                                           body: dict = None,
                                           **kwargs
                                           ) -> Union[Dict[str, Union[int, dict]], Result]:
        """PATCH Update Discovered Vendor Relevance.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/saas-security/UpdateDiscoveredVendorRelevance

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "primary_domain": "string",
                    "reason": "string",
                    "relevance": "string"
                }
        primary_domain : str
            Vendor primary domain, as returned by the GET.
        reason : str
            Why the relevance was changed.
        relevance : str
            The new relevance.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = update_discovered_vendor_relevance_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="UpdateDiscoveredVendorRelevance",
            body=body
            )

    ConnectCheckTagV3 = connect_check_tag
    CreateAppJournalCommentV3 = create_app_journal_comment
    CreateCheckJournalCommentV3 = create_check_journal_comment
    CreateDiscoveredVendorJournalCommentV3 = create_discovered_vendor_journal_comment_v3
    CreateUserJournalCommentV3 = create_user_journal_comment
    DisconnectCheckTagV3 = disconnect_check_tag
    GetAiAgentDetails = get_ai_agent_details
    GetAiAgentsInventory = get_ai_agents_inventory
    GetAppJournalV3 = get_app_journal
    GetCheckJournalV3 = get_check_journal
    GetCheckParamsV3 = get_check_params
    GetCheckTagsV3 = get_check_tags
    GetDiscoveredInstances = get_discovered_instances
    GetDiscoveredVendorDevices = get_discovered_vendor_devices
    GetDiscoveredVendorJournalV3 = get_discovered_vendor_journal_v3
    GetDiscoveredVendors = get_discovered_vendors
    GetMetricsV3 = get_metrics
    GetAlertsV3 = get_alerts
    GetAppInventoryUsers = get_application_users
    GetAppInventory = get_application_inventory
    GetSecurityCheckAffectedV3 = get_security_check
    DismissAffectedEntityV3 = dismiss_affected_entity
    DismissSecurityCheckV3 = dismiss_security_check
    GetSecurityCheckChangeLogV3 = get_security_check_change_log
    GetSecurityChecksV3 = get_security_checks
    GetSecurityCheckComplianceV3 = get_security_check_compliance
    GetUserJournalV3 = get_user_journal
    GetVendorDetails = get_vendor_details
    IntegrationBuilderEndTransactionV3 = complete_integration_upload
    IntegrationBuilderResetV3 = reset_integration_builder
    IntegrationBuilderGetStatusV3 = get_integration_builder_status
    IntegrationBuilderUploadV3 = upload_integration_builder
    GetAssetInventoryV3 = get_asset_inventory
    GetDeviceInventoryV3 = get_device_inventory
    GetIntegrationsV3 = get_integrations
    GetActivityMonitorV3 = get_activity_monitor
    GetSupportedSaasV3 = get_supported_saas
    GetSystemLogsV3 = get_system_logs
    GetSystemUsersV3 = get_system_users
    GetUserInventoryV3 = get_user_inventory
    RestoreAffectedEntityV3 = restore_affected_entity
    RestoreSecurityCheckV3 = restore_security_check
    SaveIntegrationV3 = save_integration_v3
    SetCheckImpactV3 = set_check_impact
    SetCheckParamV3 = set_check_param
    UpdateDiscoveredVendorRelevance = update_discovered_vendor_relevance
