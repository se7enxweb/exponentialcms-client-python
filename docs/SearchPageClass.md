# SearchPageClass


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**identifier** | **str** |  | 
**name** | **str** |  | 
**count** | **int** | Hits of the class; null when the engine does not count them. | 
**selected** | **bool** |  | 

## Example

```python
from exponentialcms_client.models.search_page_class import SearchPageClass

# TODO update the JSON string below
json = "{}"
# create an instance of SearchPageClass from a JSON string
search_page_class_instance = SearchPageClass.from_json(json)
# print the JSON string representation of the object
print(SearchPageClass.to_json())

# convert the object into a dict
search_page_class_dict = search_page_class_instance.to_dict()
# create an instance of SearchPageClass from a dict
search_page_class_from_dict = SearchPageClass.from_dict(search_page_class_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


