# SeoRedirect


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**source** | **str** |  | 
**target** | **str** |  | 
**status** | **int** |  | 
**siteaccess** | **str** | Empty: every siteaccess. | 
**language** | **str** |  | 
**modified** | **str** |  | 

## Example

```python
from exponentialcms_client.models.seo_redirect import SeoRedirect

# TODO update the JSON string below
json = "{}"
# create an instance of SeoRedirect from a JSON string
seo_redirect_instance = SeoRedirect.from_json(json)
# print the JSON string representation of the object
print(SeoRedirect.to_json())

# convert the object into a dict
seo_redirect_dict = seo_redirect_instance.to_dict()
# create an instance of SeoRedirect from a dict
seo_redirect_from_dict = SeoRedirect.from_dict(seo_redirect_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


