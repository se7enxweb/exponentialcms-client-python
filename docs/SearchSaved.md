# SearchSaved


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**q** | **str** |  | 
**section_id** | **int** |  | 
**subtree_id** | **int** |  | 
**folder_id** | **int** | The bookmark folder (0: the top level). | 

## Example

```python
from exponentialcms_client.models.search_saved import SearchSaved

# TODO update the JSON string below
json = "{}"
# create an instance of SearchSaved from a JSON string
search_saved_instance = SearchSaved.from_json(json)
# print the JSON string representation of the object
print(SearchSaved.to_json())

# convert the object into a dict
search_saved_dict = search_saved_instance.to_dict()
# create an instance of SearchSaved from a dict
search_saved_from_dict = SearchSaved.from_dict(search_saved_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


