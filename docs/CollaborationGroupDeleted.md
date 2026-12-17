# CollaborationGroupDeleted


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**main_group_id** | **int** | The items of the group and its subgroups are here now. | 

## Example

```python
from exponentialcms_client.models.collaboration_group_deleted import CollaborationGroupDeleted

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationGroupDeleted from a JSON string
collaboration_group_deleted_instance = CollaborationGroupDeleted.from_json(json)
# print the JSON string representation of the object
print(CollaborationGroupDeleted.to_json())

# convert the object into a dict
collaboration_group_deleted_dict = collaboration_group_deleted_instance.to_dict()
# create an instance of CollaborationGroupDeleted from a dict
collaboration_group_deleted_from_dict = CollaborationGroupDeleted.from_dict(collaboration_group_deleted_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


