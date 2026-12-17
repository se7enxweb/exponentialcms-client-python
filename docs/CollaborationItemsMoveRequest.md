# CollaborationItemsMoveRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group_id** | **int** |  | 

## Example

```python
from exponentialcms_client.models.collaboration_items_move_request import CollaborationItemsMoveRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationItemsMoveRequest from a JSON string
collaboration_items_move_request_instance = CollaborationItemsMoveRequest.from_json(json)
# print the JSON string representation of the object
print(CollaborationItemsMoveRequest.to_json())

# convert the object into a dict
collaboration_items_move_request_dict = collaboration_items_move_request_instance.to_dict()
# create an instance of CollaborationItemsMoveRequest from a dict
collaboration_items_move_request_from_dict = CollaborationItemsMoveRequest.from_dict(collaboration_items_move_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


