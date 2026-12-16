# Version

The contract: versions and hashes, to detect drift.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**api** | **int** | The major version of this API. | 
**api_versions** | **List[int]** |  | 
**openapi** | [**VersionOpenapi**](VersionOpenapi.md) |  | 
**schema_hash** | **str** | The hash of the OpenAPI document (X-Exponential-Schema). | 
**graphql** | [**VersionGraphql**](VersionGraphql.md) |  | 
**kernel** | **str** |  | 
**siteaccess** | **str** |  | 
**classes** | **int** |  | 

## Example

```python
from exponentialcms_client.models.version import Version

# TODO update the JSON string below
json = "{}"
# create an instance of Version from a JSON string
version_instance = Version.from_json(json)
# print the JSON string representation of the object
print(Version.to_json())

# convert the object into a dict
version_dict = version_instance.to_dict()
# create an instance of Version from a dict
version_from_dict = Version.from_dict(version_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


