# WebhooksReplayRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**delivery** | **str** | One delivery (X-Exponential-Delivery). | [optional] 
**endpoint** | **str** | With from and to: the deliveries of this end point. | [optional] 
**var_from** | **datetime** | ISO 8601, inclusive. | [optional] 
**to** | **datetime** | ISO 8601, inclusive; at most 7 days after from. | [optional] 
**result** | **str** | Which deliveries of the range, by their last attempt. | [optional] [default to 'gave-up']

## Example

```python
from exponentialcms_client.models.webhooks_replay_request import WebhooksReplayRequest

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksReplayRequest from a JSON string
webhooks_replay_request_instance = WebhooksReplayRequest.from_json(json)
# print the JSON string representation of the object
print(WebhooksReplayRequest.to_json())

# convert the object into a dict
webhooks_replay_request_dict = webhooks_replay_request_instance.to_dict()
# create an instance of WebhooksReplayRequest from a dict
webhooks_replay_request_from_dict = WebhooksReplayRequest.from_dict(webhooks_replay_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


