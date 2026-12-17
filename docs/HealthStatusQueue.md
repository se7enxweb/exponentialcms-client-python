# HealthStatusQueue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**available** | **bool** |  | 
**installed** | **bool** |  | [optional] 
**workers** | **int** |  | [optional] 

## Example

```python
from exponentialcms_client.models.health_status_queue import HealthStatusQueue

# TODO update the JSON string below
json = "{}"
# create an instance of HealthStatusQueue from a JSON string
health_status_queue_instance = HealthStatusQueue.from_json(json)
# print the JSON string representation of the object
print(HealthStatusQueue.to_json())

# convert the object into a dict
health_status_queue_dict = health_status_queue_instance.to_dict()
# create an instance of HealthStatusQueue from a dict
health_status_queue_from_dict = HealthStatusQueue.from_dict(health_status_queue_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


