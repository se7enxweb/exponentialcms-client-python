# CachePurgeRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tags** | **List[str]** |  | [optional] 
**all** | **bool** |  | [optional] [default to False]
**dry_run** | **bool** |  | [optional] [default to False]

## Example

```python
from exponentialcms_client.models.cache_purge_request import CachePurgeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CachePurgeRequest from a JSON string
cache_purge_request_instance = CachePurgeRequest.from_json(json)
# print the JSON string representation of the object
print(CachePurgeRequest.to_json())

# convert the object into a dict
cache_purge_request_dict = cache_purge_request_instance.to_dict()
# create an instance of CachePurgeRequest from a dict
cache_purge_request_from_dict = CachePurgeRequest.from_dict(cache_purge_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


