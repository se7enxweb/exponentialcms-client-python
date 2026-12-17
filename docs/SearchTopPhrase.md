# SearchTopPhrase


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**phrase** | **str** |  | 
**count** | **int** |  | 
**average_hits** | **float** | Hits per search, on average. | 

## Example

```python
from exponentialcms_client.models.search_top_phrase import SearchTopPhrase

# TODO update the JSON string below
json = "{}"
# create an instance of SearchTopPhrase from a JSON string
search_top_phrase_instance = SearchTopPhrase.from_json(json)
# print the JSON string representation of the object
print(SearchTopPhrase.to_json())

# convert the object into a dict
search_top_phrase_dict = search_top_phrase_instance.to_dict()
# create an instance of SearchTopPhrase from a dict
search_top_phrase_from_dict = SearchTopPhrase.from_dict(search_top_phrase_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


