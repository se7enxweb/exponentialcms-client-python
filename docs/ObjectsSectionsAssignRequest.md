# ObjectsSectionsAssignRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**scope** | **str** | subtree: everything below; inherited: below, where it has the section of the node; object: the node&#39;s object only. | [optional] [default to 'subtree']

## Example

```python
from exponentialcms_client.models.objects_sections_assign_request import ObjectsSectionsAssignRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsSectionsAssignRequest from a JSON string
objects_sections_assign_request_instance = ObjectsSectionsAssignRequest.from_json(json)
# print the JSON string representation of the object
print(ObjectsSectionsAssignRequest.to_json())

# convert the object into a dict
objects_sections_assign_request_dict = objects_sections_assign_request_instance.to_dict()
# create an instance of ObjectsSectionsAssignRequest from a dict
objects_sections_assign_request_from_dict = ObjectsSectionsAssignRequest.from_dict(objects_sections_assign_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


