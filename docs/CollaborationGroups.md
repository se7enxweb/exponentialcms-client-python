# CollaborationGroups


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**main_group_id** | **int** |  | 
**items** | [**List[CollaborationGroup]**](CollaborationGroup.md) |  | 

## Example

```python
from exponentialcms_client.models.collaboration_groups import CollaborationGroups

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationGroups from a JSON string
collaboration_groups_instance = CollaborationGroups.from_json(json)
# print the JSON string representation of the object
print(CollaborationGroups.to_json())

# convert the object into a dict
collaboration_groups_dict = collaboration_groups_instance.to_dict()
# create an instance of CollaborationGroups from a dict
collaboration_groups_from_dict = CollaborationGroups.from_dict(collaboration_groups_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


