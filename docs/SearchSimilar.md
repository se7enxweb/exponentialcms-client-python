# SearchSimilar


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**terms** | **List[str]** | The words of the location that were searched for. | 
**hits** | [**List[SearchHit]**](SearchHit.md) |  | 

## Example

```python
from exponentialcms_client.models.search_similar import SearchSimilar

# TODO update the JSON string below
json = "{}"
# create an instance of SearchSimilar from a JSON string
search_similar_instance = SearchSimilar.from_json(json)
# print the JSON string representation of the object
print(SearchSimilar.to_json())

# convert the object into a dict
search_similar_dict = search_similar_instance.to_dict()
# create an instance of SearchSimilar from a dict
search_similar_from_dict = SearchSimilar.from_dict(search_similar_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


