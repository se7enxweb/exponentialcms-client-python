# CommunityPollResults


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**question** | **str** |  | 
**total** | **int** |  | 
**choices** | [**List[CommunityChoice]**](CommunityChoice.md) |  | 

## Example

```python
from exponentialcms_client.models.community_poll_results import CommunityPollResults

# TODO update the JSON string below
json = "{}"
# create an instance of CommunityPollResults from a JSON string
community_poll_results_instance = CommunityPollResults.from_json(json)
# print the JSON string representation of the object
print(CommunityPollResults.to_json())

# convert the object into a dict
community_poll_results_dict = community_poll_results_instance.to_dict()
# create an instance of CommunityPollResults from a dict
community_poll_results_from_dict = CommunityPollResults.from_dict(community_poll_results_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


