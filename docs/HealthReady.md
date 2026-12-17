# HealthReady


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | 
**checks** | [**List[HealthCheck]**](HealthCheck.md) | The checks by name; empty for a request without setup/system_info. | 

## Example

```python
from exponentialcms_client.models.health_ready import HealthReady

# TODO update the JSON string below
json = "{}"
# create an instance of HealthReady from a JSON string
health_ready_instance = HealthReady.from_json(json)
# print the JSON string representation of the object
print(HealthReady.to_json())

# convert the object into a dict
health_ready_dict = health_ready_instance.to_dict()
# create an instance of HealthReady from a dict
health_ready_from_dict = HealthReady.from_dict(health_ready_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


