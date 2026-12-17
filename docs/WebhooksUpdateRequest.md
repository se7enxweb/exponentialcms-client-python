# WebhooksUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | http:// or https:// with a host, no user or password. | [optional] 
**events** | **List[str]** | The events it wants (webhooks.eventKinds); none: every content event. | [optional] 
**site_accesses** | **List[str]** | Only events of these siteaccesses; none: all. | [optional] 
**classes** | **List[str]** | Only events of these class identifiers; none: all but the excluded ones. | [optional] 
**subtrees** | **List[int]** | Only events below these node ids. | [optional] 
**delivery** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 

## Example

```python
from exponentialcms_client.models.webhooks_update_request import WebhooksUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksUpdateRequest from a JSON string
webhooks_update_request_instance = WebhooksUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(WebhooksUpdateRequest.to_json())

# convert the object into a dict
webhooks_update_request_dict = webhooks_update_request_instance.to_dict()
# create an instance of WebhooksUpdateRequest from a dict
webhooks_update_request_from_dict = WebhooksUpdateRequest.from_dict(webhooks_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


