# SearchSavedList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[SearchSaved]**](SearchSaved.md) |  | 

## Example

```python
from exponentialcms_client.models.search_saved_list import SearchSavedList

# TODO update the JSON string below
json = "{}"
# create an instance of SearchSavedList from a JSON string
search_saved_list_instance = SearchSavedList.from_json(json)
# print the JSON string representation of the object
print(SearchSavedList.to_json())

# convert the object into a dict
search_saved_list_dict = search_saved_list_instance.to_dict()
# create an instance of SearchSavedList from a dict
search_saved_list_from_dict = SearchSavedList.from_dict(search_saved_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


