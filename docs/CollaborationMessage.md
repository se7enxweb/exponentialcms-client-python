# CollaborationMessage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**author_id** | **int** |  | 
**author_name** | **str** | null when the author is gone. | 
**text** | **str** |  | 
**created** | **str** | ISO 8601. | 
**is_mine** | **bool** |  | 
**unread** | **bool** | Written by someone else after the requester last read the item. | 

## Example

```python
from exponentialcms_client.models.collaboration_message import CollaborationMessage

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationMessage from a JSON string
collaboration_message_instance = CollaborationMessage.from_json(json)
# print the JSON string representation of the object
print(CollaborationMessage.to_json())

# convert the object into a dict
collaboration_message_dict = collaboration_message_instance.to_dict()
# create an instance of CollaborationMessage from a dict
collaboration_message_from_dict = CollaborationMessage.from_dict(collaboration_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


