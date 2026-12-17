# CommunityReviews


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**summary** | [**CommunityStars**](CommunityStars.md) |  | 
**items** | [**List[CommunityEntry]**](CommunityEntry.md) |  | 

## Example

```python
from exponentialcms_client.models.community_reviews import CommunityReviews

# TODO update the JSON string below
json = "{}"
# create an instance of CommunityReviews from a JSON string
community_reviews_instance = CommunityReviews.from_json(json)
# print the JSON string representation of the object
print(CommunityReviews.to_json())

# convert the object into a dict
community_reviews_dict = community_reviews_instance.to_dict()
# create an instance of CommunityReviews from a dict
community_reviews_from_dict = CommunityReviews.from_dict(community_reviews_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


