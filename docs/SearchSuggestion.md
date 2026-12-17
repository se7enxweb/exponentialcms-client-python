# SearchSuggestion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** |  | 
**kind** | **str** |  | 
**node_id** | **int** |  | 
**url_alias** | **str** |  | 
**class_identifier** | **str** |  | 

## Example

```python
from exponentialcms_client.models.search_suggestion import SearchSuggestion

# TODO update the JSON string below
json = "{}"
# create an instance of SearchSuggestion from a JSON string
search_suggestion_instance = SearchSuggestion.from_json(json)
# print the JSON string representation of the object
print(SearchSuggestion.to_json())

# convert the object into a dict
search_suggestion_dict = search_suggestion_instance.to_dict()
# create an instance of SearchSuggestion from a dict
search_suggestion_from_dict = SearchSuggestion.from_dict(search_suggestion_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


