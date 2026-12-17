# LinksUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content_id** | **int** |  | 
**version** | **int** |  | 
**name** | **str** |  | 
**node_id** | **int** |  | 
**url_alias** | **str** |  | 

## Example

```python
from exponentialcms_client.models.links_usage import LinksUsage

# TODO update the JSON string below
json = "{}"
# create an instance of LinksUsage from a JSON string
links_usage_instance = LinksUsage.from_json(json)
# print the JSON string representation of the object
print(LinksUsage.to_json())

# convert the object into a dict
links_usage_dict = links_usage_instance.to_dict()
# create an instance of LinksUsage from a dict
links_usage_from_dict = LinksUsage.from_dict(links_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


