# CollaborationItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**type** | **str** |  | 
**type_name** | **str** |  | 
**state** | **str** |  | 
**title** | **str** |  | 
**object_id** | **int** |  | 
**version** | **int** |  | 
**author_id** | **int** |  | 
**author_name** | **str** | The name of the user who started the item. | 
**is_creator** | **bool** |  | 
**is_approver** | **bool** |  | 
**unread** | **bool** | Not opened since it changed, or messages of others not read. | 
**unread_messages** | **int** |  | 
**message_count** | **int** |  | 
**group_id** | **int** | The requester&#39;s group the item is filed in (0: none). | 
**group_title** | **str** |  | 
**created** | **str** | ISO 8601. | 
**modified** | **str** | ISO 8601. | 

## Example

```python
from exponentialcms_client.models.collaboration_item import CollaborationItem

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationItem from a JSON string
collaboration_item_instance = CollaborationItem.from_json(json)
# print the JSON string representation of the object
print(CollaborationItem.to_json())

# convert the object into a dict
collaboration_item_dict = collaboration_item_instance.to_dict()
# create an instance of CollaborationItem from a dict
collaboration_item_from_dict = CollaborationItem.from_dict(collaboration_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


