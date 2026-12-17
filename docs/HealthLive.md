# HealthLive


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | 
**time** | **str** | The server time, ISO 8601. | 

## Example

```python
from exponentialcms_client.models.health_live import HealthLive

# TODO update the JSON string below
json = "{}"
# create an instance of HealthLive from a JSON string
health_live_instance = HealthLive.from_json(json)
# print the JSON string representation of the object
print(HealthLive.to_json())

# convert the object into a dict
health_live_dict = health_live_instance.to_dict()
# create an instance of HealthLive from a dict
health_live_from_dict = HealthLive.from_dict(health_live_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


