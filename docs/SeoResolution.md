# SeoResolution


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** | The address asked for, normalized. | 
**kind** | **str** |  | 
**status** | **int** | The HTTP status the site answers: 200, 301, 302, 303, 307, 308, 403 or 404. | 
**location** | **str** | redirect: the target, an address of the site (leading slash) or a full URL. | 
**node_id** | **int** |  | 
**content_id** | **int** |  | 
**class_identifier** | **str** |  | 
**canonical** | **str** | content: the main address of the location (leading slash). | 
**kernel_error** | **int** | The kernel error the site shows for the address (eZError kernel numbers): 1 access denied (forbidden), 3 not available (no such location), 20 module not found (nothing at the address); null for every other answer. | [optional] 

## Example

```python
from exponentialcms_client.models.seo_resolution import SeoResolution

# TODO update the JSON string below
json = "{}"
# create an instance of SeoResolution from a JSON string
seo_resolution_instance = SeoResolution.from_json(json)
# print the JSON string representation of the object
print(SeoResolution.to_json())

# convert the object into a dict
seo_resolution_dict = seo_resolution_instance.to_dict()
# create an instance of SeoResolution from a dict
seo_resolution_from_dict = SeoResolution.from_dict(seo_resolution_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


