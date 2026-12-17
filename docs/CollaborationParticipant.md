# CollaborationParticipant


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The user id, or the user group&#39;s object id. | 
**type** | **str** |  | 
**role** | **str** |  | 
**name** | **str** | The user&#39;s or group&#39;s name; null when it is gone. | 
**is_me** | **bool** |  | 

## Example

```python
from exponentialcms_client.models.collaboration_participant import CollaborationParticipant

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationParticipant from a JSON string
collaboration_participant_instance = CollaborationParticipant.from_json(json)
# print the JSON string representation of the object
print(CollaborationParticipant.to_json())

# convert the object into a dict
collaboration_participant_dict = collaboration_participant_instance.to_dict()
# create an instance of CollaborationParticipant from a dict
collaboration_participant_from_dict = CollaborationParticipant.from_dict(collaboration_participant_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


