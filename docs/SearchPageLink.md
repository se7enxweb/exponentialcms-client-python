# SearchPageLink


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | class, section, subtree, language, mode, ... (a chip), or spellcheck. | 
**label** | **str** |  | 
**query** | **str** | The view parameters of the search it links to, e.g. /(text)/easter. | 

## Example

```python
from exponentialcms_client.models.search_page_link import SearchPageLink

# TODO update the JSON string below
json = "{}"
# create an instance of SearchPageLink from a JSON string
search_page_link_instance = SearchPageLink.from_json(json)
# print the JSON string representation of the object
print(SearchPageLink.to_json())

# convert the object into a dict
search_page_link_dict = search_page_link_instance.to_dict()
# create an instance of SearchPageLink from a dict
search_page_link_from_dict = SearchPageLink.from_dict(search_page_link_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


