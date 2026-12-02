"""Internal payload handling library - Forensics.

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


def validate_hec_collection_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a ValidateCollectionV1 request.

    {
        "collection": {
            "collector": "string",
            "name": "string",
            "options": "string"
        },
        "platform": "string"
    }
    """
    returned_payload = {}
    keys = ["collection", "platform"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    collection_keys = ["collector", "name", "options"]
    if "collection" not in returned_payload:
        returned_payload["collection"] = {}
    for key in collection_keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload["collection"][key] = passed_keywords.get(key)

    return returned_payload


def update_hec_collections_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a PutCollectionsV1 request.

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
    """
    returned_payload = {}
    keys = ["aids", "collection_tag", "config_id", "deadline", "ffcids", "id", "platform", "priority", "self_destruct"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def create_hec_collections_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a PostCollectionsV1 request.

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
    """
    returned_payload = {}
    keys = ["aids", "collection_tag", "config_id", "deadline", "ffcids", "id", "platform", "priority", "self_destruct"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def deploy_hec_collector_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a PostDeployV1 request.

    {
        "aids": [
            "string"
        ],
        "no_proxy": true,
        "proxy_host": "string",
        "proxy_port": 0,
        "queue_offline": true
    }
    """
    returned_payload = {}
    keys = ["aids", "no_proxy", "proxy_host", "proxy_port", "queue_offline"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def shutdown_hec_collectors_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a PostCollectorsV1 request.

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
    """
    returned_payload = {}
    keys = ["aids", "ffcids", "force", "platform", "self_destruct"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def validate_hec_config_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a ValidateConfigV1 request.

    {
        "collections": [
            "string"
        ],
        "description": "string",
        "id": "string",
        "is_default": true,
        "name": "string",
        "platform": "string",
        "tag": "string"
    }
    """
    returned_payload = {}
    keys = ["collections", "description", "id", "is_default", "name", "platform", "tag"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def upsert_hec_config_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a PutConfigsV1 request.

    {
        "collections": [
            "string"
        ],
        "description": "string",
        "id": "string",
        "is_default": true,
        "name": "string",
        "platform": "string",
        "tag": "string"
    }
    """
    returned_payload = {}
    keys = ["collections", "description", "id", "is_default", "name", "platform", "tag"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def create_hec_config_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a PostConfigsV1 request.

    {
        "collections": [
            "string"
        ],
        "description": "string",
        "id": "string",
        "is_default": true,
        "name": "string",
        "platform": "string",
        "tag": "string"
    }
    """
    returned_payload = {}
    keys = ["collections", "description", "id", "is_default", "name", "platform", "tag"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload
