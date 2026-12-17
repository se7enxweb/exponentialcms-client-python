# EditorialVersion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**version** | **int** |  | 
**status** | **str** |  | 
**creator_id** | **int** |  | 
**mine** | **bool** |  | 
**created** | **str** | ISO 8601. | 
**modified** | **str** | ISO 8601. | 
**initial_language** | **str** |  | 
**languages** | **List[str]** |  | 

## Example

```python
from exponentialcms_client.models.editorial_version import EditorialVersion

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialVersion from a JSON string
editorial_version_instance = EditorialVersion.from_json(json)
# print the JSON string representation of the object
print(EditorialVersion.to_json())

# convert the object into a dict
editorial_version_dict = editorial_version_instance.to_dict()
# create an instance of EditorialVersion from a dict
editorial_version_from_dict = EditorialVersion.from_dict(editorial_version_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


