# HealthWebhook


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**endpoint** | **str** |  | 
**waiting** | **int** |  | 
**failed** | **int** |  | 
**last_result** | **str** |  | [optional] 
**last_time** | **int** |  | [optional] 

## Example

```python
from exponentialcms_client.models.health_webhook import HealthWebhook

# TODO update the JSON string below
json = "{}"
# create an instance of HealthWebhook from a JSON string
health_webhook_instance = HealthWebhook.from_json(json)
# print the JSON string representation of the object
print(HealthWebhook.to_json())

# convert the object into a dict
health_webhook_dict = health_webhook_instance.to_dict()
# create an instance of HealthWebhook from a dict
health_webhook_from_dict = HealthWebhook.from_dict(health_webhook_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


