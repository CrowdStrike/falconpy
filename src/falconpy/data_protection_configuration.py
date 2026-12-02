"""CrowdStrike Falcon DataProtectionConfiguration API interface class.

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
# pylint: disable=C0302
from typing import Dict, Union
from ._util import force_default, process_service_request, handle_single_argument
from ._payload import entities_web_location_group_create_payload, entities_web_location_group_patch_payload
from ._result import Result
from ._service_class import ServiceClass
from ._endpoint._data_protection_configuration import _data_protection_configuration_endpoints as Endpoints
from ._payload._data_protection_configuration import (
    data_protection_classification_payload,
    data_protection_cloud_app_payload,
    data_protection_content_pattern_payload,
    data_protection_enterprise_account_payload,
    data_protection_sensitivity_label_payload,
    data_protection_policy_payload,
    data_protection_web_locations_payload,
    data_protection_policy_precedence_payload,
    data_protection_local_application_payload,
    data_protection_local_application_group_payload
    )


# pylint: disable=R0904
class DataProtectionConfiguration(ServiceClass):
    """The only requirement to instantiate an instance of this class is one of the following.

    - a valid client_id and client_secret provided as keywords.
    - a credential dictionary with client_id and client_secret containing valid API credentials.
      {
          "client_id": "CLIENT_ID_HERE",
          "client_secret": "CLIENT_SECRET_HERE"
      }
    - a previously-authenticated instance of the authentication service class (oauth2.py).
    - a valid token provided by the authentication service class (oauth2.py).
    """

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_classification(self: object,
                           *args,
                           parameters: dict = None,
                           **kwargs
                           ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get the classifications that match the provided ids.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#
        /data-protection-configuration/entities.classification.get.v2

        Keyword arguments
        -----------------
        ids : str or list[str]
            IDs of the classifications to get.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_classification_get_v2",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_classification(self: object, body: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Create classifications.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.classification.post.v2

        Keyword arguments
        -----------------
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "resources": [
                        {
                        "classification_properties": {
                            "content_patterns": [
                            "string"
                            ],
                            "evidence_duplication_enabled": true,
                            "file_types": [
                            "string"
                            ],
                            "protection_mode": "monitor",
                            "rules": [
                            {
                                "ad_groups": [
                                "string"
                                ],
                                "ad_users": [
                                "string"
                                ],
                                "created_time_stamp": "string",
                                "description": "string",
                                "detection_severity": "informational",
                                "enable_printer_egress": true,
                                "enable_usb_devices": true,
                                "enable_web_locations": true,
                                "id": "string",
                                "modified_time_stamp": "string",
                                "notify_end_user": true,
                                "response_action": "allow",
                                "trigger_detection": true,
                                "user_scope": "all",
                                "web_locations": [
                                "string"
                                ],
                                "web_locations_scope": "all"
                            }
                            ],
                            "sensitivity_labels": [
                            "string"
                            ],
                            "web_sources": [
                            "string"
                            ]
                        },
                        "name": "string"
                        }
                    ]
                }
        classification_properties : dict
            The properties of the new classification.
        name : str
            The name of the new classification.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_classification_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_classification_post_v2",
            body=body
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def update_classifications(self: object, body: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update classifications.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.classification.patch.v2

        Keyword arguments
        -----------------
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "resources": [
                        {
                        "id": "string",
                        "classification_properties": {
                            "content_patterns": [
                            "string"
                            ],
                            "evidence_duplication_enabled": true,
                            "file_types": [
                            "string"
                            ],
                            "protection_mode": "monitor",
                            "rules": [
                            {
                                "ad_groups": [
                                "string"
                                ],
                                "ad_users": [
                                "string"
                                ],
                                "created_time_stamp": "string",
                                "description": "string",
                                "detection_severity": "informational",
                                "enable_printer_egress": true,
                                "enable_usb_devices": true,
                                "enable_web_locations": true,
                                "id": "string",
                                "modified_time_stamp": "string",
                                "notify_end_user": true,
                                "response_action": "allow",
                                "trigger_detection": true,
                                "user_scope": "all",
                                "web_locations": [
                                "string"
                                ],
                                "web_locations_scope": "all"
                            }
                            ],
                            "sensitivity_labels": [
                            "string"
                            ],
                            "web_sources": [
                            "string"
                            ]
                        },
                        "name": "string"
                        }
                    ]
                }
        id : str
            The ID of the classification to update. String. Required for update operations.
        classification_properties : dict
            The properties of the classification.
        name : str
            The name of the classification.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_classification_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_classification_patch_v2",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_classification(self: object,
                              *args,
                              parameters: dict = None,
                              **kwargs
                              ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Delete classifications that match the provided ids.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#
        /data-protection-configuration/entities.classification.delete.v2

        Keyword arguments
        -----------------
        ids : str or list[str]
            IDs of the classifications to delete.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_classification_delete_v2",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_cloud_application(self: object,
                              *args,
                              parameters: dict = None,
                              **kwargs
                              ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get a particular cloud-application.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.cloud-application.get

        Keyword arguments
        -----------------
        ids : str or list[str]
            The cloud application id(s) to get.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_cloud_application_get",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_cloud_application(self: object, body: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Persist the given cloud application for the provided entity instance.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.cloud-application.create

        Keyword arguments
        -----------------
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "description": "string",
                    "name": "string",
                    "urls": [
                        {
                        "fqdn": "string",
                        "path": "string"
                        }
                    ]
                }
        description : str
            The description of the cloud application.
        name : str
            The name of the cloud application.
        urls : list[dict]
            The fields contain the FQDN and the path.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_cloud_app_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_cloud_application_create",
            body=body
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def update_cloud_application(self: object,
                                 body: dict = None,
                                 parameters: dict = None,
                                 **kwargs
                                 ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update a cloud application.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.cloud-application.patch

        Keyword arguments
        -----------------
        id : str
            The cloud app id to update.
        body : dict
            The new cloud-application definition.
                {
                    "description": "string",
                    "name": "string",
                    "urls": [
                        {
                        "fqdn": "string",
                        "path": "string"
                        }
                    ]
                }
        description : str
            The description of the cloud application.
        name : str
            The name of the cloud application.
        urls : list[dict]
            The fields contain the FQDN and the path.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_cloud_app_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_cloud_application_patch",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_cloud_application(self: object,
                                 *args,
                                 parameters: dict = None,
                                 **kwargs
                                 ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Delete cloud application.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.cloud-application.delete

        Keyword arguments
        -----------------
        ids : str or list[str]
            The id of the cloud application to delete.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_cloud_application_delete",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_content_pattern(self: object,
                            *args,
                            parameters: dict = None,
                            **kwargs
                            ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get a particular content-pattern(s).

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.content-pattern.get

        Keyword arguments
        -----------------
        ids : str or list[str]
            The content-pattern id(s) to get.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_content_pattern_get",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_content_pattern(self: object, body: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Persist the given content pattern for the provided entity instance.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.content-pattern.create

        Keyword arguments
        -----------------
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "category": "string",
                    "description": "string",
                    "example": "string",
                    "min_match_threshold": 0,
                    "name": "string",
                    "regexes": [
                        "string"
                    ],
                    "region": "string"
                }
        category : str
            The content pattern category.
        description : str
            The description of the content pattern.
        example : str
            The new content pattern demonstration.
        min_match_threshold : int
        name : str
            The name of the new content pattern.
        regexes : str or list[str]
        region : str
            The region for the content pattern.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_content_pattern_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_content_pattern_create",
            body=body
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def update_content_pattern(self: object,
                               body: dict = None,
                               parameters: dict = None,
                               **kwargs
                               ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update a content pattern.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.content-pattern.patch

        Keyword arguments
        -----------------
        id : str
            The id of the content pattern to patch.
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "category": "string",
                    "description": "string",
                    "example": "string",
                    "min_match_threshold": 0,
                    "name": "string",
                    "regexes": [
                        "string"
                    ],
                    "region": "string"
                }
        category : str
            The content pattern category.
        description : str
            The description of the content pattern.
        example : str
            The new content pattern demonstration.
        min_match_threshold : int
        name : str
            The name of the new content pattern.
        regexes : str or list[str]
        region : str
            The region for the content pattern.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_content_pattern_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_content_pattern_patch",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_content_pattern(self: object,
                               *args,
                               parameters: dict = None,
                               **kwargs
                               ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Delete content pattern.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.content-pattern.delete

        Keyword arguments
        -----------------
        ids : str or list[str]
            The id(s) of the content pattern to delete.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_content_pattern_delete",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def update_policy_precedence(self: object, body: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update policy precedence.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.policy.precedence.post.v1

        Keyword arguments
        -----------------
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "resources": [
                        {
                            "platform": "string",
                            "precedence": [
                                "string"
                            ]
                        }
                    ]
                }
        platform : str
            The platform for the policy precedence update (e.g., 'win' or 'mac')
        precedence : str or list[str]
            Ordered list of policy IDs defining the precedence order.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_policy_precedence_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_policy_precedence_post_v1",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_enterprise_account(self: object,
                               *args,
                               parameters: dict = None,
                               **kwargs
                               ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get a particular enterprise-account(s).

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.enterprise-account.get

        Keyword arguments
        -----------------
        ids : str or list[str]
            The enterprise-account id(s) to get.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_enterprise_account_get",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_enterprise_account(self: object, body: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Persist the given enterprise account for the provided entity instance.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.enterprise-account.create

        Keyword arguments
        -----------------
        body : dict
            Definition of enterprise-account to create.
                {
                    "application_group_id": "string",
                    "domains": [
                        "string"
                    ],
                    "name": "string",
                    "plugin_config_id": "string"
                }
        application_group_id : str
        domains : str or list[str]
        name : str
            The name of the enterprise account.
        plugin_config_id : str

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_enterprise_account_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_enterprise_account_create",
            keywords=kwargs,
            body=body
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def update_enterprise_account(self: object,
                                  body: dict = None,
                                  parameters: dict = None,
                                  **kwargs
                                  ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update a enterprise account.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.enterprise-account.patch

        Keyword arguments
        -----------------
        id : str
            The id of the enterprise account to update.
        body : dict
            Definition of enterprise-account to create.
                {
                    "application_group_id": "string",
                    "domains": [
                        "string"
                    ],
                    "id": "string",
                    "name": "string",
                    "plugin_config_id": "string"
                }
        application_group_id : str
        domains : str or list[str]
        name : str
            The name of the enterprise account.
        plugin_config_id : str
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_enterprise_account_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_enterprise_account_patch",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_enterprise_account(self: object,
                                  *args,
                                  parameters: dict = None,
                                  **kwargs
                                  ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Delete enterprise account.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.enterprise-account.delete

        Keyword arguments
        -----------------
        ids : str or list[str]
            The id of the enterprise account to delete.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_enterprise_account_delete",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "id")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_file_type(self: object, *args, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get a particular file-type.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.file-type.get

        Keyword arguments
        -----------------
        ids : str or list[str]
            The file-type id(s) to get.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_file_type_get",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_sensitivity_label(self: object,
                              *args,
                              parameters: dict = None,
                              **kwargs
                              ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get sensitivity label matching the IDs (V2).

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.file-type.get

        Keyword arguments
        -----------------
        ids : str or list[str]
            The sensitivity label entity id(s) to get.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_sensitivity_label_get_v2",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_sensitivity_label(self: object, body: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Create new sensitivity label (V2).

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.sensitivity-label.create-v2

        Keyword arguments
        -----------------
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "co_authoring": true,
                    "display_name": "string",
                    "external_id": "string",
                    "label_provider": "string",
                    "name": "string",
                    "plugins_configuration_id": "string",
                    "synced": true
                }
        co_authoring : bool
        display_name : str
        external_id : str
        label_provider : str
        name : str
            The name of the new sensitivity label.
        plugins_configuration_id : str
        synced : bool

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_sensitivity_label_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_sensitivity_label_create_v2",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_sensitivity_label(self: object,
                                 *args,
                                 parameters: dict = None,
                                 **kwargs
                                 ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Delete sensitivity labels matching the IDs (V2).

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.sensitivity-label.delete-v2

        Keyword arguments
        -----------------
        ids : str or list[str]
            The sensitivity label entity id(s) to delete.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_sensitivity_label_delete_v2",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_local_application_group(self: object,
                                    *args,
                                    parameters: dict = None,
                                    **kwargs
                                    ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get particular local application groups.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.local-application-group.get

        Keyword arguments
        -----------------
        ids : str or list[str]
            The local application group id(s) to get.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_local_application_group_get",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_local_application_group(self: object,
                                       body: dict = None,
                                       **kwargs
                                       ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Persist the given local application group for the provided entity instance.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.local-application-group.create

        Keyword arguments
        -----------------
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "description": "string",
                    "local_application_ids": [
                        "string"
                    ],
                    "name": "string"
                }
        description : str
            The description of the local application group.
        local_application_ids : str or list[str]
            List of local application IDs to include in the group.
        name : str
            The name of the local application group.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_local_application_group_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_local_application_group_create",
            body=body
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def update_local_application_group(self: object,
                                       body: dict = None,
                                       parameters: dict = None,
                                       **kwargs
                                       ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update a local application group.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.local-application-group.patch

        Keyword arguments
        -----------------
        id : str
            The local application group id to update.
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "description": "string",
                    "local_application_ids": [
                        "string"
                    ],
                    "name": "string"
                }
        description : str
            The description of the local application group.
        local_application_ids : str or list[str]
            List of local application IDs to include in the group.
        name : str
            The name of the local application group.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_local_application_group_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_local_application_group_patch",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_local_application_group(self: object,
                                       *args,
                                       parameters: dict = None,
                                       **kwargs
                                       ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Soft delete local application group.

        The application group will not be visible anymore, but will still be in the database.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.local-application-group.delete

        Keyword arguments
        -----------------
        ids : str or list[str]
            The id of the local application group to delete.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_local_application_group_delete",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_local_application(self: object,
                              *args,
                              parameters: dict = None,
                              **kwargs
                              ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get a particular local application.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.local-application.get

        Keyword arguments
        -----------------
        ids : str or list[str]
            The local application id(s) to get.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_local_application_get",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_local_application(self: object, body: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Persist the given local application for the provided entity instance.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.local-application.create

        Keyword arguments
        -----------------
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "apply_rules_for_children_processes": true,
                    "executable_name": "string",
                    "group_ids": [
                        "string"
                    ],
                    "name": "string"
                }
        apply_rules_for_children_processes : bool
            Whether to apply rules for children processes
            of this application.
        executable_name : str
            The executable name of the local application.
        group_ids : str or list[str]
            List of group IDs to associate with this local application.
        name : str
            The name of the local application.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_local_application_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_local_application_create",
            body=body
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def update_local_application(self: object,
                                 body: dict = None,
                                 parameters: dict = None,
                                 **kwargs
                                 ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update a local application.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.local-application.patch

        Keyword arguments
        -----------------
        id : str
            The local application id to update.
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "apply_rules_for_children_processes": true,
                    "executable_name": "string",
                    "group_ids": [
                        "string"
                    ],
                    "name": "string"
                }
        apply_rules_for_children_processes : bool
            Whether to apply rules for children processes
            of this application.
        executable_name : str
            The executable name of the local application.
        group_ids : str or list[str]
            List of group IDs to associate with this local application.
        name : str
            The name of the local application.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_local_application_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_local_application_patch",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_local_application(self: object,
                                 *args,
                                 parameters: dict = None,
                                 **kwargs
                                 ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Soft delete local application.

        The application will not be visible anymore, but will still be in the database.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.local-application.delete

        Keyword arguments
        -----------------
        ids : str or list[str]
            The id of the local application to delete.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_local_application_delete",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_policies(self: object, *args, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get policies that match the provided ids.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.policy.get.v2

        Keyword arguments
        -----------------
        ids : str or list[str]
            IDs of the policies to get.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_policy_get_v2",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def create_policy(self: object,
                      body: dict = None,
                      parameters: dict = None,
                      **kwargs
                      ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Create policies.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.policy.post.v2

        Keyword arguments
        -----------------
        platform_name : str
            platform name of the policies to update, either 'win' or 'mac'.
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "resources": [
                        {
                        "description": "string",
                        "name": "string",
                        "policy_properties": {
                            "allow_notifications": "default",
                            "be_exclude_domains": "string",
                            "be_paste_clipboard_max_size": 0,
                            "be_paste_clipboard_max_size_unit": "Bytes",
                            "be_paste_clipboard_min_size": 0,
                            "be_paste_clipboard_min_size_unit": "Bytes",
                            "be_paste_clipboard_over_size_behaviour_block": true,
                            "be_paste_timeout_duration_milliseconds": 0,
                            "be_paste_timeout_response": "block",
                            "be_splash_custom_message": "string",
                            "be_splash_enabled": true,
                            "be_splash_message_source": "default",
                            "be_upload_timeout_duration_seconds": 0,
                            "be_upload_timeout_response": "block",
                            "block_all_data_access": true,
                            "block_notifications": "default",
                            "browsers_without_active_extension": "allow",
                            "classifications": [
                            "string"
                            ],
                            "custom_allow_notification": "string",
                            "custom_block_notification": "string",
                            "enable_clipboard_inspection": true,
                            "enable_content_inspection": true,
                            "enable_context_inspection": true,
                            "enable_end_user_notifications_unsupported_browser": true,
                            "enable_network_inspection": true,
                            "euj_dialog_box_logo": "string",
                            "euj_dialog_timeout": 0,
                            "euj_dropdown_options": {
                            "justifications": [
                                {
                                "default": true,
                                "id": "string",
                                "justification": "string",
                                "selected": true
                                }
                            ]
                            },
                            "euj_header_text": {
                            "headers": [
                                {
                                "default": true,
                                "header": "string",
                                "selected": true
                                }
                            ]
                            },
                            "euj_require_additional_details": true,
                            "euj_response_cache_timeout": 0,
                            "evidence_download_enabled": true,
                            "evidence_duplication_enabled_default": true,
                            "evidence_encrypted_enabled": true,
                            "evidence_storage_free_disk_perc": 0,
                            "evidence_storage_max_size": 0,
                            "inspection_depth": "balanced",
                            "max_file_size_to_inspect": 0,
                            "max_file_size_to_inspect_unit": "Bytes",
                            "min_confidence_level": "low",
                            "network_inspection_files_exceeding_size_limit": "block",
                            "similarity_detection": true,
                            "similarity_threshold": "10",
                            "unsupported_browsers_action": "allow"
                        },
                        "precedence": 0
                        }
                    ]
                }
        description : str
            The description of the new policy.
        name : str
            The name of the new policy.
        policy_properties : dict
            The properties of the new policy.
        precedence : int
            The order of precedence.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_policy_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_policy_post_v2",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def update_policies(self: object,
                        body: dict = None,
                        parameters: dict = None,
                        **kwargs
                        ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update policies.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.policy.patch.v2

        Keyword arguments
        -----------------
        platform_name : str
            platform name of the policies to update, either 'win' or 'mac'.
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "resources": [
                        {
                        "description": "string",
                        "host_groups": [
                            "string"
                        ],
                        "id": "string",
                        "is_enabled": true,
                        "name": "string",
                        "policy_properties": {
                            "allow_notifications": "default",
                            "be_exclude_domains": "string",
                            "be_paste_clipboard_max_size": 0,
                            "be_paste_clipboard_max_size_unit": "Bytes",
                            "be_paste_clipboard_min_size": 0,
                            "be_paste_clipboard_min_size_unit": "Bytes",
                            "be_paste_clipboard_over_size_behaviour_block": true,
                            "be_paste_timeout_duration_milliseconds": 0,
                            "be_paste_timeout_response": "block",
                            "be_splash_custom_message": "string",
                            "be_splash_enabled": true,
                            "be_splash_message_source": "default",
                            "be_upload_timeout_duration_seconds": 0,
                            "be_upload_timeout_response": "block",
                            "block_all_data_access": true,
                            "block_notifications": "default",
                            "browsers_without_active_extension": "allow",
                            "classifications": [
                            "string"
                            ],
                            "custom_allow_notification": "string",
                            "custom_block_notification": "string",
                            "enable_clipboard_inspection": true,
                            "enable_content_inspection": true,
                            "enable_context_inspection": true,
                            "enable_end_user_notifications_unsupported_browser": true,
                            "enable_network_inspection": true,
                            "euj_dialog_box_logo": "string",
                            "euj_dialog_timeout": 0,
                            "euj_dropdown_options": {
                            "justifications": [
                                {
                                "default": true,
                                "id": "string",
                                "justification": "string",
                                "selected": true
                                }
                            ]
                            },
                            "euj_header_text": {
                            "headers": [
                                {
                                "default": true,
                                "header": "string",
                                "selected": true
                                }
                            ]
                            },
                            "euj_require_additional_details": true,
                            "euj_response_cache_timeout": 0,
                            "evidence_download_enabled": true,
                            "evidence_duplication_enabled_default": true,
                            "evidence_encrypted_enabled": true,
                            "evidence_storage_free_disk_perc": 0,
                            "evidence_storage_max_size": 0,
                            "inspection_depth": "balanced",
                            "max_file_size_to_inspect": 0,
                            "max_file_size_to_inspect_unit": "Bytes",
                            "min_confidence_level": "low",
                            "network_inspection_files_exceeding_size_limit": "block",
                            "similarity_detection": true,
                            "similarity_threshold": "10",
                            "unsupported_browsers_action": "allow"
                        },
                        "precedence": 0
                        }
                    ]
                }
        id : str
            The ID of the policy to update. String. Required for update operations.
        is_enabled : bool
            Flag indicating if the policy is enabled.
        host_groups : str or list[str]
            List of host group IDs to assign to the policy.
        description : str
            The description of the policy.
        name : str
            The name of the policy.
        policy_properties : dict
            The properties of the policy.
        precedence : int
            The order of precedence.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_policy_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_policy_patch_v2",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_policies(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Delete policies that match the provided ids.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.policy.delete.v2

        Keyword arguments
        -----------------
        ids : str or list[str]
            IDs of the policies to delete.
        platform_name : str
            platform name of the policies to update, either 'win' or 'mac'
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_policy_delete_v2",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_web_location(self: object,
                         *args,
                         parameters: dict = None,
                         **kwargs
                         ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get web-location entities matching the provided ID(s).

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.web-location.get-v2

        Keyword arguments
        -----------------
        ids : str or list[str]
            The web-location entity id(s) to get.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_web_location_get_v2",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_web_location(self: object, body: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Persist the given web-locations.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.web-location.create-v2

        Keyword arguments
        -----------------
        application_id : str
            Associated application ID.
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "web_locations": [
                        {
                            "application_id": "string",
                            "deleted": true,
                            "enterprise_account_id": "string",
                            "location_type": "string",
                            "name": "string",
                            "provider_location_id": "string",
                            "provider_location_name": "string",
                            "type": "string"
                        }
                    ]
                }
        application_id : str
            The ID of the application.
        deleted : bool
            Flag indicating if this location is deleted.
        enterprise_account_id : str
            Associated enterprise account ID.
        location_type : str
            Location type.
        name : str
            Location name.
        provider_location_id : str
            Provider location ID.
        provider_location_name : str
            Provider location name.
        type : str
            Type.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_web_locations_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_web_location_create_v2",
            body=body
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def update_web_location(self: object,
                            body: dict = None,
                            parameters: dict = None,
                            **kwargs
                            ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update a web-location.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.web-location.patch-v2

        Keyword arguments
        -----------------
        application_id : str
            Application ID for the location.
        body : dict
            Full body payload provided as a dictionary. Not required if using other keywords.
                {
                    "web_locations": [
                        {
                            "application_id": "string",
                            "deleted": true,
                            "enterprise_account_id": "string",
                            "location_type": "string",
                            "name": "string",
                            "provider_location_id": "string",
                            "provider_location_name": "string",
                            "type": "string"
                        }
                    ]
                }
        application_id : str
            The ID of the application.
        deleted : bool
            Flag indicating if this location is deleted.
        enterprise_account_id : str
            Associated enterprise account ID.
        location_type : str
            Location type.
        name : str
            Location name.
        provider_location_id : str
            Provider location ID.
        provider_location_name : str
            Provider location name.
        type : str
            Type.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = data_protection_web_locations_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_web_location_patch_v2",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_web_location(self: object,
                            *args,
                            parameters: dict = None,
                            **kwargs
                            ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Delete web-location.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.web-location.delete-v2

        Keyword arguments
        -----------------
        ids : str or list[str]
            The IDs of the web-location to delete.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_web_location_delete_v2",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def query_classifications(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Search for classifications that match the provided criteria.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/queries.classification.get.v2

        Keyword arguments
        -----------------
        filter : str
            Filter results by specific attributes. String.
            Allowed attributes are:
              cid                                        created_at
              created_by                                 modified_at
              modified_by                                name
              properties.content_patterns                properties.content_patterns_operator
              properties.evidence_duplication_enabled    properties.file_types
              properties.protection_mode                 properties.sensitivity_labels
              properties.web_sources
        offset : int
            The offset to start retrieving records from.
        limit : int
            The maximum records to return.
        sort : str
            The property to sort by. String.
            Allowed fields are:
                created_at          modified_at
                name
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
            operation_id="queries_classification_get_v2",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def query_cloud_applications(self: object,
                                 parameters: dict = None,
                                 **kwargs
                                 ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get all cloud-application IDs matching the query with filter.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/queries.cloud-application.get-v2

        Keyword arguments
        -----------------
        filter : str
            Optional filter for searching cloud applications. String.
            Allowed filters are:
              name                    type
              deleted                 supports_network_inspection
              application_group_id
        sort : str
            The sort instructions to order by on. String.
            Allowed values are:
                name                    type
                deleted                 supports_network_inspection
                application_group_id
        limit : int
            The number of items to return in this response (default: 100, max: 500). Integer.
            Use with the offset parameter to manage pagination of results.
        offset : int
            The offset to start retrieving records from. Integer.
            Use with the limit parameter to manage pagination of results.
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
            operation_id="queries_cloud_application_get_v2",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def query_content_patterns(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get all content-pattern IDs matching the query with filter.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/queries.content-pattern.get-v2

        Keyword arguments
        -----------------
        filter : str
            The filter to use when finding content patterns. String.
            Allowed filters are:
              name          type
              category      region
              example       created_at
              updated_at    deleted'
        sort : str
            The sort instructions to order by on. String.
            Allowed values are:
              name          type
              category      region
              example       created_at
              updated_at    deleted'
        limit : int
            The number of items to return in this response (default: 100, max: 500). Integer.
            Use with the offset parameter to manage pagination of results.
        offset : int
            The offset to start retrieving records from. Integer.
            Use with the limit parameter to manage pagination of results.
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
            operation_id="queries_content_pattern_get_v2",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def query_enterprise_accounts(self: object,
                                  parameters: dict = None,
                                  **kwargs
                                  ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get all enterprise-account IDs matching the query with filter.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/queries.enterprise-account.get-v2

        Keyword arguments
        -----------------
        filter : str
            The filter to use when finding enterprise accounts. String.
            Allowed filters are:
              name          application_group_id
              deleted       created_at
              updated_at
        sort : str
            The sort instructions to order by on. Integer.
            Allowed values are:
              name          application_group_id
              deleted       created_at
              updated_at
        limit : int
            The number of items to return in this response (default: 100, max: 500). Integer.
            Use with the offset parameter to manage pagination of results.
        offset : int
            The offset to start retrieving records from. Integer.
            Use with the limit parameter to manage pagination of results.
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
            operation_id="queries_enterprise_account_get_v2",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def query_file_type(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get all file-type IDs matching the query with filter.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/queries.file-type.get-v2

        Keyword arguments
        -----------------
        filter : str
            The filter to use when finding file types. String.
            Allowed filters are:
              name          created_at
              updated_at
        sort : str
            The sort instructions to order by on. String.
            Allowed values are
              name          created_at
              updated_at
        limit : int
            The number of items to return in this response (default: 100, max: 500). Integer.
            Use with the offset parameter to manage pagination of results.
        offset : int
            The offset to start retrieving records from. Integer.
            Use with the limit parameter to manage pagination of results.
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
            operation_id="queries_file_type_get_v2",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def query_sensitivity_label(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get all sensitivity label IDs matching the query with filter.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/queries.sensitivity-label.get-v2

        Keyword arguments
        -----------------
        filter : str
            The filter to use when finding sensitivity labels. String.
            The only allowed filters are:
              name          display_name
              external_id   deleted
        sort : str
            The sort instructions to order by on. String.
            Allowed values are:
              name          display_name
              deleted       created_at
              updated_at
        limit : int
            The number of items to return in this response (default: 100, max: 500). Integer.
            Use with the offset parameter to manage pagination of results.
        offset : int
            The offset to start retrieving records from. Integer.
            Use with the limit parameter to manage pagination of results.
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
            operation_id="queries_sensitivity_label_get_v2",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def query_local_application_groups(self: object,
                                       parameters: dict = None,
                                       **kwargs
                                       ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get all local application group IDs matching the query with filter.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/queries.local-application-group.get

        Keyword arguments
        -----------------
        filter : str
            Optional filter for searching local application groups. String.
            Allowed filters are:
              name          is_deleted
              platform      created_at
              updated_at
        limit : int
            The number of items to return in this response (default: 100, max: 500). Integer.
            Use with the offset parameter to manage pagination of results.
        offset : int
            The offset to start retrieving records from. Integer.
            Use with the limit parameter to manage pagination of results.
        sort : str
            The sort instructions to order by on. Allowed values are 'name', 'created' and 'last_updated'.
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
            operation_id="queries_local_application_group_get",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def query_local_applications(self: object,
                                 parameters: dict = None,
                                 **kwargs
                                 ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get all local-application IDs matching the query with filter.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/queries.local-application.get

        Keyword arguments
        -----------------
        filter : str
            Optional filter for searching local applications. String.
            Allowed filters are:
              name          is_deleted
              created_at    updated_at
        limit : int
            The number of items to return in this response (default: 100, max: 500). Integer.
            Use with the offset parameter to manage pagination of results.
        offset : int
            The offset to start retrieving records from. Integer.
            Use with the limit parameter to manage pagination of results.
        sort : str
            The sort instructions to order by on. Allowed values are 'name', 'executable_name', 'created' and 'last_updated'.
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
            operation_id="queries_local_application_get",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def query_policies(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Search for policies that match the provided criteria.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/queries.policy.get.v2

        Keyword arguments
        -----------------
        platform_name : str
            platform name of the policies to search, either 'win' or 'mac'
        filter : str
            Filter results by specific attributes. String.
            Allowed attributes are:
              cid                                                  created_at
              created_by                                           description
              host_groups                                          is_default
              is_enabled                                           modified_at
              modified_by                                          name
              precedence                                           properties.allow_notifications
              properties.be_exclude_domains                        properties.be_paste_clipboard_max_size
              properties.be_paste_clipboard_max_size_unit          properties.be_paste_clipboard_min_size
              properties.be_paste_clipboard_min_size_unit          properties.be_paste_clipboard_over_size_behaviour_block
              properties.be_paste_timeout_duration_milliseconds    properties.be_paste_timeout_response
              properties.be_upload_timeout_duration_seconds        properties.be_upload_timeout_response
              properties.besplash_custom_message                   properties.besplash_enabled
              properties.besplash_message_source                   properties.block_all_data_access
              properties.block_notifications                       properties.browsers_without_active_extension
              properties.classifications                           properties.custom_allow_notification
              properties.custom_block_notification                 properties.enable_clipboard_inspection
              properties.enable_clipboard_web_origin               properties.enable_content_inspection
              properties.enable_context_inspection                 properties.enable_end_user_notifications_unsupported_browser
              properties.enable_network_inspection                 properties.enable_ocr
              properties.enable_print_monitor                      properties.enable_screen_capture
              properties.euj_dialog_timeout                        properties.evidence_download_enabled
              properties.evidence_duplication_enabled_default      properties.evidence_encrypted_enabled
              properties.evidence_storage_free_disk_perc           properties.evidence_storage_max_size
              properties.inspection_depth                          properties.max_file_size_to_inspect
              properties.max_file_size_to_inspect_unit             properties.min_confidence_level
              properties.network_inspection_exclude_list_v2        properties.network_inspection_files_exceeding_size_limit
              properties.screen_capture_duration_post_event        properties.screen_capture_duration_pre_event
              properties.similarity_detection                      properties.similarity_threshold
        offset : int
            The offset to start retrieving records from.
        limit : int
            The maximum records to return.
        sort : str
            The property to sort by. String.
            Allowed fields are:
                created_at          modified_at
                name                precedence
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
            operation_id="queries_policy_get_v2",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def query_web_locations(self: object, parameters: dict = None, **kwargs) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get web-location IDs matching the query with filter.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/queries.web-location.get-v2

        Keyword arguments
        -----------------
        filter : str
            The filter to use when finding web locations. String.
            Allowed filters:
              name                      type
              deleted                   application_id
              provider_location_id      enterprise_account_id
        type : str
            The type of entity to query. String. Allowed values are:
            predefined  custom
        limit : int
            The number of items to return in this response (default: 100, max: 500).
            Use with the offset parameter to manage pagination of results.
        offset : int
            The offset to start retrieving records from. Integer.
            Use with the limit parameter to manage pagination of results.
        sort : str
            The sort instructions to order by on. Allowed values are 'name', 'type', 'deleted', 'application_id',
            'provider_location_id', 'enterprise_account_id', 'created' and 'last_updated'.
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
            operation_id="queries_web_location_get_v2",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def entities_web_location_group_create(self: object,
                                           body: dict = None,
                                           **kwargs
                                           ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Create a web location group.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.web-location-group.create

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "description": "string",
                    "name": "string",
                    "web_location_ids": [
                        "string"
                    ]
                }
        description : str
            The description value.
        name : str
            The name value.
        web_location_ids : list
            The web_location_ids value.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = entities_web_location_group_create_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_web_location_group_create",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def entities_web_location_group_delete(self: object,
                                           *args,
                                           parameters: dict = None,
                                           **kwargs
                                           ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Soft delete web location groups.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.web-location-group.delete

        Keyword arguments
        -----------------
        ids : str or list[str]
            The id(s) of the web location group to delete.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_web_location_group_delete",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def entities_web_location_group_get(self: object,
                                        *args,
                                        parameters: dict = None,
                                        **kwargs
                                        ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get specific web location groups.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.web-location-group.get

        Keyword arguments
        -----------------
        ids : str or list[str]
            The web location group id(s) to get.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        Arguments
        ---------
        When not specified, the first argument to this method is assumed to be 'ids'.
        All others are ignored.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_web_location_group_get",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def entities_web_location_group_patch(self: object,
                                          body: dict = None,
                                          parameters: dict = None,
                                          **kwargs
                                          ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update a web location group.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/entities.web-location-group.patch

        Keyword arguments
        -----------------
        id : str
            The web location group id to update.
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "description": "string",
                    "name": "string",
                    "web_location_ids": [
                        "string"
                    ]
                }
        description : str
            The description value.
        name : str
            The name value.
        web_location_ids : list
            The web_location_ids value.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = entities_web_location_group_patch_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="entities_web_location_group_patch",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def queries_web_location_group_get(self: object,
                                       parameters: dict = None,
                                       **kwargs
                                       ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get all web location group IDs matching the query with filter.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/data-protection-configuration/queries.web-location-group.get

        Keyword arguments
        -----------------
        filter : str
            Optional filter for searching web location groups. Allowed filters are 'name' (string), 'deleted' (boolean),
            'type' (string: 'predefined' or 'custom'), 'created' and 'last_updated'
        type : str
            The type of entity to query. Allowed values are 'predefined' and 'custom'
        sort : str
            The sort instructions to order by on. Allowed values are 'name', 'created' and 'last_updated'
        limit : int
            The number of items to return in this response (default: 100, max: 500). Use with the offset parameter to
            manage pagination of results.
        offset : int
            The offset to start retrieving records from. Use with the limit parameter to manage pagination of results.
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
            operation_id="queries_web_location_group_get",
            keywords=kwargs,
            params=parameters
            )

    entities_classification_get_v2 = get_classification
    entities_classification_post_v2 = create_classification
    entities_classification_patch_v2 = update_classifications
    entities_classification_delete_v2 = delete_classification
    entities_cloud_application_get = get_cloud_application
    entities_cloud_application_create = create_cloud_application
    entities_cloud_application_patch = update_cloud_application
    entities_cloud_application_delete = delete_cloud_application
    entities_content_pattern_get = get_content_pattern
    entities_content_pattern_create = create_content_pattern
    entities_content_pattern_patch = update_content_pattern
    entities_content_pattern_delete = delete_content_pattern
    entities_policy_precedence_post_v1 = update_policy_precedence
    entities_enterprise_account_get = get_enterprise_account
    entities_enterprise_account_create = create_enterprise_account
    entities_enterprise_account_patch = update_enterprise_account
    entities_enterprise_account_delete = delete_enterprise_account
    entities_file_type_get = get_file_type
    entities_sensitivity_label_get_v2 = get_sensitivity_label
    entities_sensitivity_label_create_v2 = create_sensitivity_label
    entities_sensitivity_label_delete_v2 = delete_sensitivity_label
    entities_local_application_group_get = get_local_application_group
    entities_local_application_group_create = create_local_application_group
    entities_local_application_group_patch = update_local_application_group
    entities_local_application_group_delete = delete_local_application_group
    entities_local_application_get = get_local_application
    entities_local_application_create = create_local_application
    entities_local_application_patch = update_local_application
    entities_local_application_delete = delete_local_application
    entities_policy_get_v2 = get_policies
    entities_policy_post_v2 = create_policy
    entities_policy_patch_v2 = update_policies
    entities_policy_delete_v2 = delete_policies
    entities_web_location_get_v2 = get_web_location
    entities_web_location_create_v2 = create_web_location
    entities_web_location_patch_v2 = update_web_location
    entities_web_location_delete_v2 = delete_web_location
    queries_classification_get_v2 = query_classifications
    queries_cloud_application_get_v2 = query_cloud_applications
    queries_content_pattern_get_v2 = query_content_patterns
    queries_enterprise_account_get_v2 = query_enterprise_accounts
    queries_file_type_get_v2 = query_file_type
    queries_sensitivity_label_get_v2 = query_sensitivity_label
    queries_local_application_group_get = query_local_application_groups
    queries_local_application_get = query_local_applications
    queries_policy_get_v2 = query_policies
    queries_web_location_get_v2 = query_web_locations
