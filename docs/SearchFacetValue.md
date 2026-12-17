# SearchFacetValue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** |  | 
**name** | **str** |  | 
**count** | **int** |  | 

## Example

```python
from exponentialcms_client.models.search_facet_value import SearchFacetValue

# TODO update the JSON string below
json = "{}"
# create an instance of SearchFacetValue from a JSON string
search_facet_value_instance = SearchFacetValue.from_json(json)
# print the JSON string representation of the object
print(SearchFacetValue.to_json())

# convert the object into a dict
search_facet_value_dict = search_facet_value_instance.to_dict()
# create an instance of SearchFacetValue from a dict
search_facet_value_from_dict = SearchFacetValue.from_dict(search_facet_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


