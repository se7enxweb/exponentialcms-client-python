# HealthStatusHashes


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**openapi** | **str** |  | 
**graphql** | **str** |  | 
**operations** | **str** |  | 

## Example

```python
from exponentialcms_client.models.health_status_hashes import HealthStatusHashes

# TODO update the JSON string below
json = "{}"
# create an instance of HealthStatusHashes from a JSON string
health_status_hashes_instance = HealthStatusHashes.from_json(json)
# print the JSON string representation of the object
print(HealthStatusHashes.to_json())

# convert the object into a dict
health_status_hashes_dict = health_status_hashes_instance.to_dict()
# create an instance of HealthStatusHashes from a dict
health_status_hashes_from_dict = HealthStatusHashes.from_dict(health_status_hashes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


