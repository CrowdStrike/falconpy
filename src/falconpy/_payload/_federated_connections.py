"""Internal payload handling library - FederatedConnections.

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


def post_federated_connections_config_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a PostFederatedConnectionsConfig request.

    {
        "cluster_url": "string",
        "connection_id": "string",
        "view_token": "string"
    }
    """
    returned_payload = {}
    keys = ["cluster_url", "connection_id", "view_token"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def patch_federated_connections_config_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a PatchFederatedConnectionsConfig request.

    {
        "cluster_url": "string",
        "view_token": "string"
    }
    """
    returned_payload = {}
    keys = ["cluster_url", "view_token"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def create_federated_connection_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a CreateFederatedConnection request.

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
    """
    returned_payload = {}
    keys = [
        "appID",
        "connection_description",
        "connection_name",
        "custom",
        "enable_parser_selection",
        "is_host_enrichment_enabled",
        "is_user_enrichment_enabled",
        "selected_ingest_sources",
        "selected_parser",
        "selected_plugin_config_id",
        "selected_timezone",
        "selected_vendor_name",
        "selected_vendor_product_name"
    ]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def update_federated_connection_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a UpdateFederatedConnection request.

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
    """
    returned_payload = {}
    keys = [
        "appID",
        "connection_description",
        "connection_name",
        "custom",
        "enable_parser_selection",
        "is_host_enrichment_enabled",
        "is_user_enrichment_enabled",
        "selected_ingest_sources",
        "selected_parser",
        "selected_plugin_config_id",
        "selected_timezone",
        "selected_vendor_name",
        "selected_vendor_product_name"
    ]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload
