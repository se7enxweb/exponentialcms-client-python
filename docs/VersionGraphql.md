# VersionGraphql


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** |  | 
**url** | **str** |  | 
**sdl_url** | **str** |  | 
**schema_hash** | **str** |  | 

## Example

```python
from exponentialcms_client.models.version_graphql import VersionGraphql

# TODO update the JSON string below
json = "{}"
# create an instance of VersionGraphql from a JSON string
version_graphql_instance = VersionGraphql.from_json(json)
# print the JSON string representation of the object
print(VersionGraphql.to_json())

# convert the object into a dict
version_graphql_dict = version_graphql_instance.to_dict()
# create an instance of VersionGraphql from a dict
version_graphql_from_dict = VersionGraphql.from_dict(version_graphql_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


