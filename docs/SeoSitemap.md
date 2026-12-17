# SeoSitemap


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**subtree** | **int** |  | 
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**entries** | [**List[SeoSitemapEntry]**](SeoSitemapEntry.md) |  | 

## Example

```python
from exponentialcms_client.models.seo_sitemap import SeoSitemap

# TODO update the JSON string below
json = "{}"
# create an instance of SeoSitemap from a JSON string
seo_sitemap_instance = SeoSitemap.from_json(json)
# print the JSON string representation of the object
print(SeoSitemap.to_json())

# convert the object into a dict
seo_sitemap_dict = seo_sitemap_instance.to_dict()
# create an instance of SeoSitemap from a dict
seo_sitemap_from_dict = SeoSitemap.from_dict(seo_sitemap_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


