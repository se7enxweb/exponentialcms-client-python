# WebhooksEventKind


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **str** |  | 
**origin** | **str** |  | 
**description** | **str** |  | 

## Example

```python
from exponentialcms_client.models.webhooks_event_kind import WebhooksEventKind

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksEventKind from a JSON string
webhooks_event_kind_instance = WebhooksEventKind.from_json(json)
# print the JSON string representation of the object
print(WebhooksEventKind.to_json())

# convert the object into a dict
webhooks_event_kind_dict = webhooks_event_kind_instance.to_dict()
# create an instance of WebhooksEventKind from a dict
webhooks_event_kind_from_dict = WebhooksEventKind.from_dict(webhooks_event_kind_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


