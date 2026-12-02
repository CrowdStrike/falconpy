"""CrowdStrike Falcon Forensics API interface class.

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
from typing import Dict, Union
from ._util import force_default, process_service_request, handle_single_argument
from ._payload import create_hec_collections_payload, create_hec_config_payload, deploy_hec_collector_payload
from ._payload import shutdown_hec_collectors_payload, update_hec_collections_payload, upsert_hec_config_payload
from ._payload import validate_hec_collection_payload, validate_hec_config_payload
from ._result import Result
from ._service_class import ServiceClass
from ._endpoint._forensics import _forensics_endpoints as Endpoints


class Forensics(ServiceClass):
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
    def get_hec_collection_counts(self: object,
                                  parameters: dict = None,
                                  **kwargs
                                  ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get Collection counts by field names: collection_tag and state.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/GetCollectionCountsByV1

        Keyword arguments
        -----------------
        filter : str
            FQL filter.
        limit : str
            Limit.
        offset : str
            Offset.
        sort : str
            Sort. Available values: collection_tag|asc, collection_tag|desc, state|asc, state|desc.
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
            operation_id="GetCollectionCountsByV1",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_combined_hec_collections(self: object,
                                     parameters: dict = None,
                                     **kwargs
                                     ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get Collections with given IDs, Platform, Agent/Collector IDs, States.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/GetCombinedCollectionsV1

        Keyword arguments
        -----------------
        ids : list
            Collection IDs.
        filter : str
            FQL filter.
        limit : str
            Limit.
        offset : str
            Offset.
        sort : str
            Sort. Available values: deadline|asc, deadline|desc, id|asc, id|desc, priority|asc, priority|desc, state|asc,
            state|desc, modified_timestamp|asc, modified_timestamp|desc.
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
            operation_id="GetCombinedCollectionsV1",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_combined_hec_collectors(self: object,
                                    parameters: dict = None,
                                    **kwargs
                                    ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get collectors for the given Customer ID.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/GetCombinedCollectorsV1

        Keyword arguments
        -----------------
        ids : list
            Collector IDs.
        filter : str
            FQL filter.
        limit : str
            Limit.
        offset : str
            Offset.
        sort : str
            Sort. String.
            Available values:
                  None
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
            operation_id="GetCombinedCollectorsV1",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_combined_hec_configs(self: object,
                                 parameters: dict = None,
                                 **kwargs
                                 ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get Configurations for the given Customer ID.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/GetCombinedConfigsV1

        Keyword arguments
        -----------------
        ids : list
            Configuration IDs.
        filter : str
            FQL filter.
        limit : str
            Limit.
        offset : str
            Offset.
        sort : str
            Sort. String.
            Available values:
                  None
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
            operation_id="GetCombinedConfigsV1",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_combined_hec_templates(self: object,
                                   parameters: dict = None,
                                   **kwargs
                                   ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get Templates with the given IDs.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/GetCombinedTemplatesV1

        Keyword arguments
        -----------------
        ids : list
            Template IDs.
        filter : str
            FQL filter.
        limit : str
            Limit.
        offset : str
            Offset.
        sort : str
            Sort. Available values: id|asc, id|desc, name|asc, name|desc, modified_timestamp|asc, modified_timestamp|desc.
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
            operation_id="GetCombinedTemplatesV1",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def validate_hec_collection(self: object,
                                body: dict = None,
                                **kwargs
                                ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Validate a configuration collection.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/ValidateCollectionV1

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "collection": {
                        "collector": "string",
                        "name": "string",
                        "options": "string"
                    },
                    "platform": "string"
                }
        collection : dict
            The collection value.
        platform : str
            The platform value.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = validate_hec_collection_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ValidateCollectionV1",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_hec_collections(self: object,
                            parameters: dict = None,
                            **kwargs
                            ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get Collections with given IDs, Platform, Agent/Collector IDs, States.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/GetCollectionsV1

        Keyword arguments
        -----------------
        ids : list
            Collection IDs.
        platform : str
            Platform. Available values: windows, linux, mac.
        aids : list
            Agent IDs.
        ffcids : list
            Falcon Forensics Collector IDs.
        states : list
            Falcon Forensics Collection States.
        sort : str
            Sort. Available values: deadline|asc, deadline|desc, id|asc, id|desc, priority|asc, priority|desc, state|asc,
            state|desc, modified_timestamp|asc, modified_timestamp|desc.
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
            operation_id="GetCollectionsV1",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def update_hec_collections(self: object,
                               body: dict = None,
                               **kwargs
                               ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update Collections.

        HTTP Method: PUT

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/PutCollectionsV1

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "aids": [
                        "string"
                    ],
                    "collection_tag": "string",
                    "config_id": "string",
                    "deadline": "string",
                    "ffcids": [
                        "string"
                    ],
                    "id": "string",
                    "platform": "string",
                    "priority": 0,
                    "self_destruct": true
                }
        aids : list
            The aids value.
        collection_tag : str
            The collection_tag value.
        config_id : str
            The config_id value.
        deadline : str
            The deadline value.
        ffcids : list
            The ffcids value.
        id : str
            The id value.
        platform : str
            The platform value.
        priority : int
            The priority value.
        self_destruct : bool
            The self_destruct value.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = update_hec_collections_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="PutCollectionsV1",
            body=body
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_hec_collections(self: object,
                               body: dict = None,
                               **kwargs
                               ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Create Collections.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/PostCollectionsV1

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "aids": [
                        "string"
                    ],
                    "collection_tag": "string",
                    "config_id": "string",
                    "deadline": "string",
                    "ffcids": [
                        "string"
                    ],
                    "id": "string",
                    "platform": "string",
                    "priority": 0,
                    "self_destruct": true
                }
        aids : list
            The aids value.
        collection_tag : str
            The collection_tag value.
        config_id : str
            The config_id value.
        deadline : str
            The deadline value.
        ffcids : list
            The ffcids value.
        id : str
            The id value.
        platform : str
            The platform value.
        priority : int
            The priority value.
        self_destruct : bool
            The self_destruct value.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = create_hec_collections_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="PostCollectionsV1",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_hec_collections(self: object,
                               *args,
                               parameters: dict = None,
                               **kwargs
                               ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Cancel Collections.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/DeleteCollectionsV1

        Keyword arguments
        -----------------
        ids : str or list[str]
            Collection IDs.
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
            operation_id="DeleteCollectionsV1",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def deploy_hec_collector(self: object,
                             body: dict = None,
                             **kwargs
                             ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Deploy collector to managed endpoints.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/PostDeployV1

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "aids": [
                        "string"
                    ],
                    "no_proxy": true,
                    "proxy_host": "string",
                    "proxy_port": 0,
                    "queue_offline": true
                }
        aids : list
            The aids value.
        no_proxy : bool
            The no_proxy value.
        proxy_host : str
            The proxy_host value.
        proxy_port : int
            The proxy_port value.
        queue_offline : bool
            The queue_offline value.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = deploy_hec_collector_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="PostDeployV1",
            body=body
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def shutdown_hec_collectors(self: object,
                                body: dict = None,
                                **kwargs
                                ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Shutdown collectors with self_destruct option.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/PostCollectorsV1

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "aids": [
                        "string"
                    ],
                    "ffcids": [
                        "string"
                    ],
                    "force": true,
                    "platform": "string",
                    "self_destruct": true
                }
        aids : list
            The aids value.
        ffcids : list
            The ffcids value.
        force : bool
            The force value.
        platform : str
            The platform value.
        self_destruct : bool
            The self_destruct value.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = shutdown_hec_collectors_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="PostCollectorsV1",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_hec_collectors(self: object,
                           parameters: dict = None,
                           **kwargs
                           ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get collectors.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/GetCollectorsV1

        Keyword arguments
        -----------------
        ids : list
            Collector IDs.
        platform : str
            Platform. Available values: windows, linux, mac.
        sort : str
            Sort. String.
            Available values:
                  None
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
            operation_id="GetCollectorsV1",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def download_hec_config(self: object,
                            parameters: dict = None,
                            **kwargs
                            ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Download offline Configuration file using ID.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/GetConfigDownloadV1

        Keyword arguments
        -----------------
        id : str
            Configuration ID.
        collection_tag : str
            Configuration Collection Tag.
        self_destruct : bool
            Self-Destruct config.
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
            operation_id="GetConfigDownloadV1",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def validate_hec_config(self: object,
                            body: dict = None,
                            **kwargs
                            ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Validate a custom configuration.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/ValidateConfigV1

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "collections": [
                        {
                            "collector": "string",
                            "name": "string",
                            "options": "string"
                        }
                    ],
                    "description": "string",
                    "id": "string",
                    "is_default": true,
                    "name": "string",
                    "platform": "string",
                    "tag": "string"
                }
        collections : list
            The collections value.
        description : str
            The description value.
        id : str
            The id value.
        is_default : bool
            The is_default value.
        name : str
            The name value.
        platform : str
            The platform value.
        tag : str
            The tag value.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = validate_hec_config_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ValidateConfigV1",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_hec_configs(self: object,
                        *args,
                        parameters: dict = None,
                        **kwargs
                        ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get Configurations with the given IDs.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/GetConfigsV1

        Keyword arguments
        -----------------
        ids : str or list[str]
            Configuration IDs.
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
            operation_id="GetConfigsV1",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def upsert_hec_config(self: object,
                          body: dict = None,
                          **kwargs
                          ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Create or replaces an existing custom configuration.

        HTTP Method: PUT

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/PutConfigsV1

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "collections": [
                        {
                            "collector": "string",
                            "name": "string",
                            "options": "string"
                        }
                    ],
                    "description": "string",
                    "id": "string",
                    "is_default": true,
                    "name": "string",
                    "platform": "string",
                    "tag": "string"
                }
        collections : list
            The collections value.
        description : str
            The description value.
        id : str
            The id value.
        is_default : bool
            The is_default value.
        name : str
            The name value.
        platform : str
            The platform value.
        tag : str
            The tag value.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = upsert_hec_config_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="PutConfigsV1",
            body=body
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_hec_config(self: object,
                          body: dict = None,
                          **kwargs
                          ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Create a new custom configuration.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/PostConfigsV1

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "collections": [
                        {
                            "collector": "string",
                            "name": "string",
                            "options": "string"
                        }
                    ],
                    "description": "string",
                    "id": "string",
                    "is_default": true,
                    "name": "string",
                    "platform": "string",
                    "tag": "string"
                }
        collections : list
            The collections value.
        description : str
            The description value.
        id : str
            The id value.
        is_default : bool
            The is_default value.
        name : str
            The name value.
        platform : str
            The platform value.
        tag : str
            The tag value.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = create_hec_config_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="PostConfigsV1",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_hec_config(self: object,
                          *args,
                          parameters: dict = None,
                          **kwargs
                          ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Retires a custom configuration.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/DeleteConfigsV1

        Keyword arguments
        -----------------
        ids : str or list[str]
            Configuration IDs.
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
            operation_id="DeleteConfigsV1",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_hec_templates(self: object,
                          *args,
                          parameters: dict = None,
                          **kwargs
                          ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get Templates with the given IDs.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/GetTemplatesV1

        Keyword arguments
        -----------------
        ids : str or list[str]
            Template IDs.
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
            operation_id="GetTemplatesV1",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def search_hec_collections(self: object,
                               parameters: dict = None,
                               **kwargs
                               ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Search Collections for the given Customer ID and/or Platform in states.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/SearchCollectionsV1

        Keyword arguments
        -----------------
        platform : str
            Platform. Available values: windows, linux, mac.
        states : list
            Falcon Forensics Collection States.
        aids : list
            Agent IDs.
        ffcids : list
            Falcon Forensics Collector IDs.
        filter : str
            FQL filter.
        limit : str
            Limit.
        offset : str
            Offset.
        sort : str
            Sort. Available values: deadline|asc, deadline|desc, id|asc, id|desc, priority|asc, priority|desc, state|asc,
            state|desc, modified_timestamp|asc, modified_timestamp|desc.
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
            operation_id="SearchCollectionsV1",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def search_hec_collectors(self: object,
                              parameters: dict = None,
                              **kwargs
                              ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Search Collectors for the given Customer ID and Platform.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/SearchCollectorsV1

        Keyword arguments
        -----------------
        platform : str
            Platform. Available values: windows, linux, mac.
        filter : str
            FQL filter.
        limit : str
            Limit.
        offset : str
            Offset.
        sort : str
            Sort. String.
            Available values:
                  None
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
            operation_id="SearchCollectorsV1",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def search_hec_configs(self: object,
                           parameters: dict = None,
                           **kwargs
                           ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Search Configurations for the given Customer ID.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/SearchConfigsV1

        Keyword arguments
        -----------------
        filter : str
            FQL filter.
        limit : str
            Limit.
        offset : str
            Offset.
        sort : str
            Sort. Available values: id|asc, id|desc, name|asc, name|desc, modified_timestamp|asc, modified_timestamp|desc.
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
            operation_id="SearchConfigsV1",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def search_hec_templates(self: object,
                             parameters: dict = None,
                             **kwargs
                             ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Search Templates.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/forensics/SearchTemplatesV1

        Keyword arguments
        -----------------
        filter : str
            FQL filter.
        limit : str
            Limit.
        offset : str
            Offset.
        sort : str
            Sort. Available values: id|asc, id|desc, name|asc, name|desc, modified_timestamp|asc, modified_timestamp|desc.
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
            operation_id="SearchTemplatesV1",
            keywords=kwargs,
            params=parameters
            )
    GetCollectionCountsByV1 = get_hec_collection_counts
    GetCombinedCollectionsV1 = get_combined_hec_collections
    GetCombinedCollectorsV1 = get_combined_hec_collectors
    GetCombinedConfigsV1 = get_combined_hec_configs
    GetCombinedTemplatesV1 = get_combined_hec_templates
    ValidateCollectionV1 = validate_hec_collection
    GetCollectionsV1 = get_hec_collections
    PutCollectionsV1 = update_hec_collections
    PostCollectionsV1 = create_hec_collections
    DeleteCollectionsV1 = delete_hec_collections
    PostDeployV1 = deploy_hec_collector
    PostCollectorsV1 = shutdown_hec_collectors
    GetCollectorsV1 = get_hec_collectors
    GetConfigDownloadV1 = download_hec_config
    ValidateConfigV1 = validate_hec_config
    GetConfigsV1 = get_hec_configs
    PutConfigsV1 = upsert_hec_config
    PostConfigsV1 = create_hec_config
    DeleteConfigsV1 = delete_hec_config
    GetTemplatesV1 = get_hec_templates
    SearchCollectionsV1 = search_hec_collections
    SearchCollectorsV1 = search_hec_collectors
    SearchConfigsV1 = search_hec_configs
    SearchTemplatesV1 = search_hec_templates
