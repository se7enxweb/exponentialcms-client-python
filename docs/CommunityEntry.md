# CommunityEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**object_id** | **int** |  | 
**name** | **str** |  | 
**author** | **str** | The name of the user who wrote it (the anonymous user&#39;s for a guest). | 
**mine** | **bool** | The requester wrote it (signed in). | 
**hidden** | **bool** | Hidden by a moderator (shown to those who see hidden nodes). | 
**published** | **str** |  | 
**fields** | **object** | The text fields by attribute identifier (subject, author, message, rating ...). | 

## Example

```python
from exponentialcms_client.models.community_entry import CommunityEntry

# TODO update the JSON string below
json = "{}"
# create an instance of CommunityEntry from a JSON string
community_entry_instance = CommunityEntry.from_json(json)
# print the JSON string representation of the object
print(CommunityEntry.to_json())

# convert the object into a dict
community_entry_dict = community_entry_instance.to_dict()
# create an instance of CommunityEntry from a dict
community_entry_from_dict = CommunityEntry.from_dict(community_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


