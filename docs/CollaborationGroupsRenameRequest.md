# CollaborationGroupsRenameRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | 

## Example

```python
from exponentialcms_client.models.collaboration_groups_rename_request import CollaborationGroupsRenameRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationGroupsRenameRequest from a JSON string
collaboration_groups_rename_request_instance = CollaborationGroupsRenameRequest.from_json(json)
# print the JSON string representation of the object
print(CollaborationGroupsRenameRequest.to_json())

# convert the object into a dict
collaboration_groups_rename_request_dict = collaboration_groups_rename_request_instance.to_dict()
# create an instance of CollaborationGroupsRenameRequest from a dict
collaboration_groups_rename_request_from_dict = CollaborationGroupsRenameRequest.from_dict(collaboration_groups_rename_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


