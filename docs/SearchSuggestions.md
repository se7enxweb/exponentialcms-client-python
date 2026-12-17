# SearchSuggestions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**query** | **str** |  | 
**items** | [**List[SearchSuggestion]**](SearchSuggestion.md) |  | 

## Example

```python
from exponentialcms_client.models.search_suggestions import SearchSuggestions

# TODO update the JSON string below
json = "{}"
# create an instance of SearchSuggestions from a JSON string
search_suggestions_instance = SearchSuggestions.from_json(json)
# print the JSON string representation of the object
print(SearchSuggestions.to_json())

# convert the object into a dict
search_suggestions_dict = search_suggestions_instance.to_dict()
# create an instance of SearchSuggestions from a dict
search_suggestions_from_dict = SearchSuggestions.from_dict(search_suggestions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


