# CommunityChoice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**value** | **str** |  | 
**votes** | **int** |  | 
**percent** | **float** |  | 

## Example

```python
from exponentialcms_client.models.community_choice import CommunityChoice

# TODO update the JSON string below
json = "{}"
# create an instance of CommunityChoice from a JSON string
community_choice_instance = CommunityChoice.from_json(json)
# print the JSON string representation of the object
print(CommunityChoice.to_json())

# convert the object into a dict
community_choice_dict = community_choice_instance.to_dict()
# create an instance of CommunityChoice from a dict
community_choice_from_dict = CommunityChoice.from_dict(community_choice_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


