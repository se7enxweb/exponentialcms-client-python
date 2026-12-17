# SearchTopPhrases


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[SearchTopPhrase]**](SearchTopPhrase.md) |  | 

## Example

```python
from exponentialcms_client.models.search_top_phrases import SearchTopPhrases

# TODO update the JSON string below
json = "{}"
# create an instance of SearchTopPhrases from a JSON string
search_top_phrases_instance = SearchTopPhrases.from_json(json)
# print the JSON string representation of the object
print(SearchTopPhrases.to_json())

# convert the object into a dict
search_top_phrases_dict = search_top_phrases_instance.to_dict()
# create an instance of SearchTopPhrases from a dict
search_top_phrases_from_dict = SearchTopPhrases.from_dict(search_top_phrases_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


