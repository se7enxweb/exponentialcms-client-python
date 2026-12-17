# WebhooksReplay


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[WebhooksReplayed]**](WebhooksReplayed.md) |  | 
**more** | **bool** | The time range held more than 100 deliveries: replay the rest with a later from. | 

## Example

```python
from exponentialcms_client.models.webhooks_replay import WebhooksReplay

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksReplay from a JSON string
webhooks_replay_instance = WebhooksReplay.from_json(json)
# print the JSON string representation of the object
print(WebhooksReplay.to_json())

# convert the object into a dict
webhooks_replay_dict = webhooks_replay_instance.to_dict()
# create an instance of WebhooksReplay from a dict
webhooks_replay_from_dict = WebhooksReplay.from_dict(webhooks_replay_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


