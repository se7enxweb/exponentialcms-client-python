# SearchSavedCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**q** | **str** |  | 
**name** | **str** | Default: the text. | [optional] 
**section_id** | **int** |  | [optional] 
**subtree_id** | **int** |  | [optional] 
**folder_id** | **int** | A bookmark folder of the requester. | [optional] 

## Example

```python
from exponentialcms_client.models.search_saved_create_request import SearchSavedCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchSavedCreateRequest from a JSON string
search_saved_create_request_instance = SearchSavedCreateRequest.from_json(json)
# print the JSON string representation of the object
print(SearchSavedCreateRequest.to_json())

# convert the object into a dict
search_saved_create_request_dict = search_saved_create_request_instance.to_dict()
# create an instance of SearchSavedCreateRequest from a dict
search_saved_create_request_from_dict = SearchSavedCreateRequest.from_dict(search_saved_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


