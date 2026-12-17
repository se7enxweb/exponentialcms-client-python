# CacheHttp


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | httpcache.ini [HttpCacheSettings] Enabled. | 
**hits** | **int** |  | 
**misses** | **int** |  | 
**stores** | **int** |  | 
**servers** | **int** |  | 
**since** | **str** |  | 

## Example

```python
from exponentialcms_client.models.cache_http import CacheHttp

# TODO update the JSON string below
json = "{}"
# create an instance of CacheHttp from a JSON string
cache_http_instance = CacheHttp.from_json(json)
# print the JSON string representation of the object
print(CacheHttp.to_json())

# convert the object into a dict
cache_http_dict = cache_http_instance.to_dict()
# create an instance of CacheHttp from a dict
cache_http_from_dict = CacheHttp.from_dict(cache_http_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


