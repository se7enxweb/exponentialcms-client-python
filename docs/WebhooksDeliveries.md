# WebhooksDeliveries


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[WebhooksDelivery]**](WebhooksDelivery.md) |  | 

## Example

```python
from exponentialcms_client.models.webhooks_deliveries import WebhooksDeliveries

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksDeliveries from a JSON string
webhooks_deliveries_instance = WebhooksDeliveries.from_json(json)
# print the JSON string representation of the object
print(WebhooksDeliveries.to_json())

# convert the object into a dict
webhooks_deliveries_dict = webhooks_deliveries_instance.to_dict()
# create an instance of WebhooksDeliveries from a dict
webhooks_deliveries_from_dict = WebhooksDeliveries.from_dict(webhooks_deliveries_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


