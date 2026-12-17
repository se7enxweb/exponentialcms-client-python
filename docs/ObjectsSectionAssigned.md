# ObjectsSectionAssigned


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**section_id** | **int** |  | 
**node_id** | **int** |  | 
**object_id** | **int** |  | 
**scope** | **str** |  | 

## Example

```python
from exponentialcms_client.models.objects_section_assigned import ObjectsSectionAssigned

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsSectionAssigned from a JSON string
objects_section_assigned_instance = ObjectsSectionAssigned.from_json(json)
# print the JSON string representation of the object
print(ObjectsSectionAssigned.to_json())

# convert the object into a dict
objects_section_assigned_dict = objects_section_assigned_instance.to_dict()
# create an instance of ObjectsSectionAssigned from a dict
objects_section_assigned_from_dict = ObjectsSectionAssigned.from_dict(objects_section_assigned_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


