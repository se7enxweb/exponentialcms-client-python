# CachePurge


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dry_run** | **bool** |  | 
**all** | **bool** |  | 
**tags** | **List[str]** |  | 
**http** | **str** | What the HTTP cache purged (off: it is switched off). | 
**responses** | **str** | The response cache is expired as a whole when a purge names any tag. | 

## Example

```python
from exponentialcms_client.models.cache_purge import CachePurge

# TODO update the JSON string below
json = "{}"
# create an instance of CachePurge from a JSON string
cache_purge_instance = CachePurge.from_json(json)
# print the JSON string representation of the object
print(CachePurge.to_json())

# convert the object into a dict
cache_purge_dict = cache_purge_instance.to_dict()
# create an instance of CachePurge from a dict
cache_purge_from_dict = CachePurge.from_dict(cache_purge_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


