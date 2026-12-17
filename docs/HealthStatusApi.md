# HealthStatusApi


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **int** |  | 
**content_api** | **bool** |  | 
**graphql** | **bool** |  | 
**sets** | **List[str]** |  | 

## Example

```python
from exponentialcms_client.models.health_status_api import HealthStatusApi

# TODO update the JSON string below
json = "{}"
# create an instance of HealthStatusApi from a JSON string
health_status_api_instance = HealthStatusApi.from_json(json)
# print the JSON string representation of the object
print(HealthStatusApi.to_json())

# convert the object into a dict
health_status_api_dict = health_status_api_instance.to_dict()
# create an instance of HealthStatusApi from a dict
health_status_api_from_dict = HealthStatusApi.from_dict(health_status_api_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


