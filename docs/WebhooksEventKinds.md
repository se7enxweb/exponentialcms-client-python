# WebhooksEventKinds


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[WebhooksEventKind]**](WebhooksEventKind.md) |  | 

## Example

```python
from exponentialcms_client.models.webhooks_event_kinds import WebhooksEventKinds

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksEventKinds from a JSON string
webhooks_event_kinds_instance = WebhooksEventKinds.from_json(json)
# print the JSON string representation of the object
print(WebhooksEventKinds.to_json())

# convert the object into a dict
webhooks_event_kinds_dict = webhooks_event_kinds_instance.to_dict()
# create an instance of WebhooksEventKinds from a dict
webhooks_event_kinds_from_dict = WebhooksEventKinds.from_dict(webhooks_event_kinds_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


