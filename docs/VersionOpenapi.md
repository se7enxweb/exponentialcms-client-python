# VersionOpenapi


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **str** |  | 
**url** | **str** |  | 
**hash** | **str** |  | 

## Example

```python
from exponentialcms_client.models.version_openapi import VersionOpenapi

# TODO update the JSON string below
json = "{}"
# create an instance of VersionOpenapi from a JSON string
version_openapi_instance = VersionOpenapi.from_json(json)
# print the JSON string representation of the object
print(VersionOpenapi.to_json())

# convert the object into a dict
version_openapi_dict = version_openapi_instance.to_dict()
# create an instance of VersionOpenapi from a dict
version_openapi_from_dict = VersionOpenapi.from_dict(version_openapi_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


