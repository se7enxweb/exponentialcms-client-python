# WebhooksReplayed


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**delivery** | **str** |  | 
**endpoint** | **str** |  | 
**queued** | **bool** |  | 
**reason** | **str** | Why it was not queued, null when it was: pending (still waiting in the outbox), not_found, endpoint_gone, event_gone (no longer in the event journal, or a test ping), recipient_only, not_wanted (the end point no longer asks for it), not_written. | 

## Example

```python
from exponentialcms_client.models.webhooks_replayed import WebhooksReplayed

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksReplayed from a JSON string
webhooks_replayed_instance = WebhooksReplayed.from_json(json)
# print the JSON string representation of the object
print(WebhooksReplayed.to_json())

# convert the object into a dict
webhooks_replayed_dict = webhooks_replayed_instance.to_dict()
# create an instance of WebhooksReplayed from a dict
webhooks_replayed_from_dict = WebhooksReplayed.from_dict(webhooks_replayed_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


