# WebhooksDelivery


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**time** | **str** | ISO 8601. | 
**delivery** | **str** | The delivery id (X-Exponential-Delivery), the same on every attempt. | 
**endpoint** | **str** |  | 
**event** | **str** |  | 
**event_id** | **str** |  | 
**object_id** | **int** |  | 
**attempt** | **int** |  | 
**status** | **int** | The HTTP status of the receiver; 0 when none answered. | 
**ms** | **int** |  | 
**result** | **str** |  | 
**error** | **str** |  | 

## Example

```python
from exponentialcms_client.models.webhooks_delivery import WebhooksDelivery

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksDelivery from a JSON string
webhooks_delivery_instance = WebhooksDelivery.from_json(json)
# print the JSON string representation of the object
print(WebhooksDelivery.to_json())

# convert the object into a dict
webhooks_delivery_dict = webhooks_delivery_instance.to_dict()
# create an instance of WebhooksDelivery from a dict
webhooks_delivery_from_dict = WebhooksDelivery.from_dict(webhooks_delivery_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


