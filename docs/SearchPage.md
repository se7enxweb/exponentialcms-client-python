# SearchPage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**requested** | **bool** | A search was asked for (false: the empty page). | 
**engine** | **str** | kernel (the built-in engine) or ezfind. | 
**text** | **str** |  | 
**text_shortened** | **bool** |  | 
**failed** | **bool** | The engine could not run the search. | 
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** | Hits per page. | 
**sort** | **str** | The sort order in effect (name_asc, modified_desc, ...). | 
**sorts** | **List[str]** | The sort orders the engine offers, in the order of the filter bar. | 
**has_filters** | **bool** |  | 
**query** | **str** | This search as view parameters without the page: the suffix of the pager&#39;s addresses. | 
**chips** | [**List[SearchPageLink]**](SearchPageLink.md) | The active filters, each linking to the search without it. | 
**spellcheck** | [**SearchPageLink**](SearchPageLink.md) |  | 
**subtrees** | **List[int]** | The node ids the search is limited to by the request. | 
**class_groups** | [**List[SearchPageClassGroup]**](SearchPageClassGroup.md) | The content type filter as the site&#39;s search page offers it ([SiteSearchSuggestSettings] ExcludeClasses, IncludeClasses; classes without hits left out where the engine counts them). | 
**hits** | [**List[SearchPageHit]**](SearchPageHit.md) |  | 

## Example

```python
from exponentialcms_client.models.search_page import SearchPage

# TODO update the JSON string below
json = "{}"
# create an instance of SearchPage from a JSON string
search_page_instance = SearchPage.from_json(json)
# print the JSON string representation of the object
print(SearchPage.to_json())

# convert the object into a dict
search_page_dict = search_page_instance.to_dict()
# create an instance of SearchPage from a dict
search_page_from_dict = SearchPage.from_dict(search_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


