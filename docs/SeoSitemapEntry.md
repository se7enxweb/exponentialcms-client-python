# SeoSitemapEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**content_id** | **int** |  | 
**path** | **str** |  | 
**class_identifier** | **str** |  | 
**modified** | **str** | ISO 8601 (lastmod). | 
**depth** | **int** |  | 

## Example

```python
from exponentialcms_client.models.seo_sitemap_entry import SeoSitemapEntry

# TODO update the JSON string below
json = "{}"
# create an instance of SeoSitemapEntry from a JSON string
seo_sitemap_entry_instance = SeoSitemapEntry.from_json(json)
# print the JSON string representation of the object
print(SeoSitemapEntry.to_json())

# convert the object into a dict
seo_sitemap_entry_dict = seo_sitemap_entry_instance.to_dict()
# create an instance of SeoSitemapEntry from a dict
seo_sitemap_entry_from_dict = SeoSitemapEntry.from_dict(seo_sitemap_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


