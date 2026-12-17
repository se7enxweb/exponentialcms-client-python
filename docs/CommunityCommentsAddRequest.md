# CommunityCommentsAddRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**fields** | **object** | Attribute identifier &#x3D;&gt; text (the text fields of the class: subject, author, message ...). | 

## Example

```python
from exponentialcms_client.models.community_comments_add_request import CommunityCommentsAddRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CommunityCommentsAddRequest from a JSON string
community_comments_add_request_instance = CommunityCommentsAddRequest.from_json(json)
# print the JSON string representation of the object
print(CommunityCommentsAddRequest.to_json())

# convert the object into a dict
community_comments_add_request_dict = community_comments_add_request_instance.to_dict()
# create an instance of CommunityCommentsAddRequest from a dict
community_comments_add_request_from_dict = CommunityCommentsAddRequest.from_dict(community_comments_add_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


