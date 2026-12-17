# CommunityEntries


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**items** | [**List[CommunityEntry]**](CommunityEntry.md) |  | 

## Example

```python
from exponentialcms_client.models.community_entries import CommunityEntries

# TODO update the JSON string below
json = "{}"
# create an instance of CommunityEntries from a JSON string
community_entries_instance = CommunityEntries.from_json(json)
# print the JSON string representation of the object
print(CommunityEntries.to_json())

# convert the object into a dict
community_entries_dict = community_entries_instance.to_dict()
# create an instance of CommunityEntries from a dict
community_entries_from_dict = CommunityEntries.from_dict(community_entries_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


