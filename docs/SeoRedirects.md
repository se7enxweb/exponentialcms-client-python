# SeoRedirects


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | 
**items** | [**List[SeoRedirect]**](SeoRedirect.md) |  | 

## Example

```python
from exponentialcms_client.models.seo_redirects import SeoRedirects

# TODO update the JSON string below
json = "{}"
# create an instance of SeoRedirects from a JSON string
seo_redirects_instance = SeoRedirects.from_json(json)
# print the JSON string representation of the object
print(SeoRedirects.to_json())

# convert the object into a dict
seo_redirects_dict = seo_redirects_instance.to_dict()
# create an instance of SeoRedirects from a dict
seo_redirects_from_dict = SeoRedirects.from_dict(seo_redirects_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


