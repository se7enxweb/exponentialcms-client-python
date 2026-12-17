# CommunityStars


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**average** | **float** |  | 
**count** | **int** |  | 
**stars** | **List[int]** | The number of reviews with 1, 2, 3, 4 and 5 stars. | 

## Example

```python
from exponentialcms_client.models.community_stars import CommunityStars

# TODO update the JSON string below
json = "{}"
# create an instance of CommunityStars from a JSON string
community_stars_instance = CommunityStars.from_json(json)
# print the JSON string representation of the object
print(CommunityStars.to_json())

# convert the object into a dict
community_stars_dict = community_stars_instance.to_dict()
# create an instance of CommunityStars from a dict
community_stars_from_dict = CommunityStars.from_dict(community_stars_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


