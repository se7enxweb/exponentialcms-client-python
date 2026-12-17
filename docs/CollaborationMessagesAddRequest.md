# CollaborationMessagesAddRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** |  | 

## Example

```python
from exponentialcms_client.models.collaboration_messages_add_request import CollaborationMessagesAddRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationMessagesAddRequest from a JSON string
collaboration_messages_add_request_instance = CollaborationMessagesAddRequest.from_json(json)
# print the JSON string representation of the object
print(CollaborationMessagesAddRequest.to_json())

# convert the object into a dict
collaboration_messages_add_request_dict = collaboration_messages_add_request_instance.to_dict()
# create an instance of CollaborationMessagesAddRequest from a dict
collaboration_messages_add_request_from_dict = CollaborationMessagesAddRequest.from_dict(collaboration_messages_add_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


