"""CrowdStrike Falcon FederatedConnections API interface class.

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
from ._payload import (
    patch_federated_connections_config_payload,
    post_federated_connections_config_payload,
    create_federated_connection_payload,
    update_federated_connection_payload,
    )
from ._result import Result
from ._service_class import ServiceClass
from ._endpoint._federated_connections import _federated_connections_endpoints as Endpoints


class FederatedConnections(ServiceClass):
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

    @force_default(defaults=["body"], default_types=["dict"])
    def post_federated_connections_config(self: object,
                                          body: dict = None,
                                          **kwargs
                                          ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Create configuration for a federated connection.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/federated-connections/PostFederatedConnectionsConfig

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "cluster_url": "string",
                    "connection_id": "string",
                    "view_token": "string"
                }
        cluster_url : str
            URL of the external cluster.
        connection_id : str
            ID of the federated connection.
        view_token : str
            token for accessing external cluster.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = post_federated_connections_config_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="PostFederatedConnectionsConfig",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_federated_connections_config(self: object,
                                            parameters: dict = None,
                                            **kwargs
                                            ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Delete configuration for a federated connection.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/federated-connections/DeleteFederatedConnectionsConfig

        Keyword arguments
        -----------------
        connection_id : str
            Connection ID to delete configuration for.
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
            operation_id="DeleteFederatedConnectionsConfig",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def patch_federated_connections_config(self: object,
                                           body: dict = None,
                                           parameters: dict = None,
                                           **kwargs
                                           ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update configuration for a federated connection.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/federated-connections/PatchFederatedConnectionsConfig

        Keyword arguments
        -----------------
        connection_id : str
            Connection ID to update configuration for.
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "cluster_url": "string",
                    "view_token": "string"
                }
        cluster_url : str
            URL of the external cluster.
        view_token : str
            token for accessing external cluster.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = patch_federated_connections_config_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="PatchFederatedConnectionsConfig",
            keywords=kwargs,
            params=parameters,
            body=body
            )

    @force_default(defaults=["body"], default_types=["dict"])
    def create_federated_connection(self: object,
                                    body: dict = None,
                                    **kwargs
                                    ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Create a federated connection.

        HTTP Method: POST

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/federated-connections/CreateFederatedConnection

        Keyword arguments
        -----------------
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "appID": "string",
                    "connection_description": "string",
                    "connection_name": "string",
                    "custom": "string",
                    "enable_parser_selection": true,
                    "is_host_enrichment_enabled": true,
                    "is_user_enrichment_enabled": true,
                    "selected_ingest_sources": [
                        "string"
                    ],
                    "selected_parser": "string",
                    "selected_plugin_config_id": "string",
                    "selected_timezone": "string",
                    "selected_vendor_name": "string",
                    "selected_vendor_product_name": "string"
                }
        appID : str
            The appID value.
        connection_description : str
            The connection_description value.
        connection_name : str
            The connection_name value.
        custom : dict
            The custom value.
        enable_parser_selection : bool
            The enable_parser_selection value.
        is_host_enrichment_enabled : bool
            The is_host_enrichment_enabled value.
        is_user_enrichment_enabled : bool
            The is_user_enrichment_enabled value.
        selected_ingest_sources : list
            The selected_ingest_sources value.
        selected_parser : str
            The selected_parser value.
        selected_plugin_config_id : str
            The selected_plugin_config_id value.
        selected_timezone : str
            The selected_timezone value.
        selected_vendor_name : str
            The selected_vendor_name value.
        selected_vendor_product_name : str
            The selected_vendor_product_name value.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = create_federated_connection_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="CreateFederatedConnection",
            body=body
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def delete_federated_connection(self: object,
                                    *args,
                                    parameters: dict = None,
                                    **kwargs
                                    ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Delete a federated connection.

        HTTP Method: DELETE

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/federated-connections/DeleteFederatedConnectionByID

        Keyword arguments
        -----------------
        id : str or list[str]
            ID of the federated connection to delete.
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
            operation_id="DeleteFederatedConnectionByID",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "id")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def get_federated_connections(self: object,
                                  *args,
                                  parameters: dict = None,
                                  **kwargs
                                  ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Get details of federated connections by ID.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/federated-connections/GetFederatedConnectionsByIDs

        Keyword arguments
        -----------------
        ids : str or list[str]
            IDs of the federated connections to get. Up to 100 IDs.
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
            operation_id="GetFederatedConnectionsByIDs",
            keywords=kwargs,
            params=handle_single_argument(args, parameters, "ids")
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def query_federated_connections(self: object,
                                    parameters: dict = None,
                                    **kwargs
                                    ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Search for federated connections and return their IDs.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/federated-connections/QueryFederatedConnectionIDs

        Keyword arguments
        -----------------
        offset : int
            Zero-based index of the first result to return. Use with limit to page through results.
        limit : int
            Maximum number of results to return. [1-500]
        sort : str
            Field to sort results by, optionally followed by a direction of asc or desc. Supported fields: name,
            vendor_name, status, status_last_updated_at, created_at, updated_at. Example: name|desc.
        filter : str
            FQL expression to filter results by.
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
            operation_id="QueryFederatedConnectionIDs",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["body", "parameters"], default_types=["dict", "dict"])
    def update_federated_connection(self: object,
                                    body: dict = None,
                                    parameters: dict = None,
                                    **kwargs
                                    ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Update a federated connection.

        HTTP Method: PATCH

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/federated-connections/UpdateFederatedConnection

        Keyword arguments
        -----------------
        id : str
            ID of the federated connection to update.
        body : dict
            Full body payload as a JSON formatted dictionary. Not required if using other keywords.
                {
                    "appID": "string",
                    "connection_description": "string",
                    "connection_name": "string",
                    "custom": "string",
                    "enable_parser_selection": true,
                    "is_host_enrichment_enabled": true,
                    "is_user_enrichment_enabled": true,
                    "selected_ingest_sources": [
                        "string"
                    ],
                    "selected_parser": "string",
                    "selected_plugin_config_id": "string",
                    "selected_timezone": "string",
                    "selected_vendor_name": "string",
                    "selected_vendor_product_name": "string"
                }
        appID : str
            The appID value.
        connection_description : str
            The connection_description value.
        connection_name : str
            The connection_name value.
        custom : dict
            The custom value.
        enable_parser_selection : bool
            The enable_parser_selection value.
        is_host_enrichment_enabled : bool
            The is_host_enrichment_enabled value.
        is_user_enrichment_enabled : bool
            The is_user_enrichment_enabled value.
        selected_ingest_sources : list
            The selected_ingest_sources value.
        selected_parser : str
            The selected_parser value.
        selected_plugin_config_id : str
            The selected_plugin_config_id value.
        selected_timezone : str
            The selected_timezone value.
        selected_vendor_name : str
            The selected_vendor_name value.
        selected_vendor_product_name : str
            The selected_vendor_product_name value.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        if not body:
            body = update_federated_connection_payload(passed_keywords=kwargs)

        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="UpdateFederatedConnection",
            keywords=kwargs,
            params=parameters,
            body=body
            )
    CreateFederatedConnection = create_federated_connection
    DeleteFederatedConnectionByID = delete_federated_connection
    GetFederatedConnectionsByIDs = get_federated_connections
    PostFederatedConnectionsConfig = post_federated_connections_config
    DeleteFederatedConnectionsConfig = delete_federated_connections_config
    PatchFederatedConnectionsConfig = patch_federated_connections_config
    QueryFederatedConnectionIDs = query_federated_connections
    UpdateFederatedConnection = update_federated_connection
