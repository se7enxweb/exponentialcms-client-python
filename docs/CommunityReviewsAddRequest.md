# CommunityReviewsAddRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**fields** | **object** | Attribute identifier &#x3D;&gt; text (the text fields of the class: subject, author, message ...). | 

## Example

```python
from exponentialcms_client.models.community_reviews_add_request import CommunityReviewsAddRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CommunityReviewsAddRequest from a JSON string
community_reviews_add_request_instance = CommunityReviewsAddRequest.from_json(json)
# print the JSON string representation of the object
print(CommunityReviewsAddRequest.to_json())

# convert the object into a dict
community_reviews_add_request_dict = community_reviews_add_request_instance.to_dict()
# create an instance of CommunityReviewsAddRequest from a dict
community_reviews_add_request_from_dict = CommunityReviewsAddRequest.from_dict(community_reviews_add_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


