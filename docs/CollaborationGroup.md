# CollaborationGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**parent_id** | **int** | 0: a group at the top. | 
**title** | **str** |  | 
**depth** | **int** |  | 
**is_main** | **bool** | The main group: where new items land; never renamed or deleted. | 
**items** | **int** |  | 
**unread_items** | **int** |  | 

## Example

```python
from exponentialcms_client.models.collaboration_group import CollaborationGroup

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationGroup from a JSON string
collaboration_group_instance = CollaborationGroup.from_json(json)
# print the JSON string representation of the object
print(CollaborationGroup.to_json())

# convert the object into a dict
collaboration_group_dict = collaboration_group_instance.to_dict()
# create an instance of CollaborationGroup from a dict
collaboration_group_from_dict = CollaborationGroup.from_dict(collaboration_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


