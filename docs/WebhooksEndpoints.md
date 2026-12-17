# WebhooksEndpoints


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[WebhooksEndpoint]**](WebhooksEndpoint.md) |  | 

## Example

```python
from exponentialcms_client.models.webhooks_endpoints import WebhooksEndpoints

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksEndpoints from a JSON string
webhooks_endpoints_instance = WebhooksEndpoints.from_json(json)
# print the JSON string representation of the object
print(WebhooksEndpoints.to_json())

# convert the object into a dict
webhooks_endpoints_dict = webhooks_endpoints_instance.to_dict()
# create an instance of WebhooksEndpoints from a dict
webhooks_endpoints_from_dict = WebhooksEndpoints.from_dict(webhooks_endpoints_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


