# WebhooksSaved


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**endpoint** | [**WebhooksEndpoint**](WebhooksEndpoint.md) |  | 
**secret** | **str** | A new signing secret, shown this once and never again; null when the stored secret stays. | 

## Example

```python
from exponentialcms_client.models.webhooks_saved import WebhooksSaved

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksSaved from a JSON string
webhooks_saved_instance = WebhooksSaved.from_json(json)
# print the JSON string representation of the object
print(WebhooksSaved.to_json())

# convert the object into a dict
webhooks_saved_dict = webhooks_saved_instance.to_dict()
# create an instance of WebhooksSaved from a dict
webhooks_saved_from_dict = WebhooksSaved.from_dict(webhooks_saved_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


