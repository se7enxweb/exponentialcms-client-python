# CacheResponses


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entries** | **int** |  | 
**bytes** | **int** |  | 
**expired_at** | **str** |  | 

## Example

```python
from exponentialcms_client.models.cache_responses import CacheResponses

# TODO update the JSON string below
json = "{}"
# create an instance of CacheResponses from a JSON string
cache_responses_instance = CacheResponses.from_json(json)
# print the JSON string representation of the object
print(CacheResponses.to_json())

# convert the object into a dict
cache_responses_dict = cache_responses_instance.to_dict()
# create an instance of CacheResponses from a dict
cache_responses_from_dict = CacheResponses.from_dict(cache_responses_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


