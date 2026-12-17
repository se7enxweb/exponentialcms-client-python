# CommunityCommentsModerateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | **str** |  | 

## Example

```python
from exponentialcms_client.models.community_comments_moderate_request import CommunityCommentsModerateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CommunityCommentsModerateRequest from a JSON string
community_comments_moderate_request_instance = CommunityCommentsModerateRequest.from_json(json)
# print the JSON string representation of the object
print(CommunityCommentsModerateRequest.to_json())

# convert the object into a dict
community_comments_moderate_request_dict = community_comments_moderate_request_instance.to_dict()
# create an instance of CommunityCommentsModerateRequest from a dict
community_comments_moderate_request_from_dict = CommunityCommentsModerateRequest.from_dict(community_comments_moderate_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


