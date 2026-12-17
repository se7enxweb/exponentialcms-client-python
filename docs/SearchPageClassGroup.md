# SearchPageClassGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**classes** | [**List[SearchPageClass]**](SearchPageClass.md) |  | 

## Example

```python
from exponentialcms_client.models.search_page_class_group import SearchPageClassGroup

# TODO update the JSON string below
json = "{}"
# create an instance of SearchPageClassGroup from a JSON string
search_page_class_group_instance = SearchPageClassGroup.from_json(json)
# print the JSON string representation of the object
print(SearchPageClassGroup.to_json())

# convert the object into a dict
search_page_class_group_dict = search_page_class_group_instance.to_dict()
# create an instance of SearchPageClassGroup from a dict
search_page_class_group_from_dict = SearchPageClassGroup.from_dict(search_page_class_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


