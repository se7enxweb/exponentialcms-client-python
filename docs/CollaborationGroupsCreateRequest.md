# CollaborationGroupsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | 
**parent_id** | **int** | 0: at the top. | [optional] [default to 0]

## Example

```python
from exponentialcms_client.models.collaboration_groups_create_request import CollaborationGroupsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationGroupsCreateRequest from a JSON string
collaboration_groups_create_request_instance = CollaborationGroupsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(CollaborationGroupsCreateRequest.to_json())

# convert the object into a dict
collaboration_groups_create_request_dict = collaboration_groups_create_request_instance.to_dict()
# create an instance of CollaborationGroupsCreateRequest from a dict
collaboration_groups_create_request_from_dict = CollaborationGroupsCreateRequest.from_dict(collaboration_groups_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


