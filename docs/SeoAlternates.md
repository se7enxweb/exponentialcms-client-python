# SeoAlternates


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**canonical** | **str** |  | 
**alternates** | [**List[SeoAlternate]**](SeoAlternate.md) |  | 

## Example

```python
from exponentialcms_client.models.seo_alternates import SeoAlternates

# TODO update the JSON string below
json = "{}"
# create an instance of SeoAlternates from a JSON string
seo_alternates_instance = SeoAlternates.from_json(json)
# print the JSON string representation of the object
print(SeoAlternates.to_json())

# convert the object into a dict
seo_alternates_dict = seo_alternates_instance.to_dict()
# create an instance of SeoAlternates from a dict
seo_alternates_from_dict = SeoAlternates.from_dict(seo_alternates_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


