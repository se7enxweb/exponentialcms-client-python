# SearchPageHit


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**content_id** | **int** |  | 
**name** | **str** |  | 
**class_identifier** | **str** |  | 
**class_name** | **str** |  | 
**url_alias** | **str** | The URL alias of the location, without a leading slash. | 
**published** | **str** | ISO 8601. | 
**exposed** | **bool** | The content API serves the class to the requester (its fields can be read there). | 

## Example

```python
from exponentialcms_client.models.search_page_hit import SearchPageHit

# TODO update the JSON string below
json = "{}"
# create an instance of SearchPageHit from a JSON string
search_page_hit_instance = SearchPageHit.from_json(json)
# print the JSON string representation of the object
print(SearchPageHit.to_json())

# convert the object into a dict
search_page_hit_dict = search_page_hit_instance.to_dict()
# create an instance of SearchPageHit from a dict
search_page_hit_from_dict = SearchPageHit.from_dict(search_page_hit_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


