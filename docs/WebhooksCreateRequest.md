# WebhooksCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**url** | **str** | http:// or https:// with a host, no user or password. | 
**events** | **List[str]** | The events it wants (webhooks.eventKinds); none: every content event. | [optional] 
**site_accesses** | **List[str]** | Only events of these siteaccesses; none: all. | [optional] 
**classes** | **List[str]** | Only events of these class identifiers; none: all but the excluded ones. | [optional] 
**subtrees** | **List[int]** | Only events below these node ids. | [optional] 
**delivery** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 

## Example

```python
from exponentialcms_client.models.webhooks_create_request import WebhooksCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksCreateRequest from a JSON string
webhooks_create_request_instance = WebhooksCreateRequest.from_json(json)
# print the JSON string representation of the object
print(WebhooksCreateRequest.to_json())

# convert the object into a dict
webhooks_create_request_dict = webhooks_create_request_instance.to_dict()
# create an instance of WebhooksCreateRequest from a dict
webhooks_create_request_from_dict = WebhooksCreateRequest.from_dict(webhooks_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


