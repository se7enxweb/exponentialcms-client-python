# SitesSite


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**current** | **bool** | The siteaccess this request reached. | 
**public** | **bool** | Named in PublicSiteAccessList[]. | 
**locale** | **str** |  | 
**languages** | **List[str]** | SiteLanguageList[] in fallback order. | 
**root_node_id** | **int** |  | 
**design** | **str** |  | 
**url** | **str** | The address of its start page, as siteaccess_url() gives it. | 
**require_login** | **bool** | Only signed-in users see it (an administration, an intranet). | 

## Example

```python
from exponentialcms_client.models.sites_site import SitesSite

# TODO update the JSON string below
json = "{}"
# create an instance of SitesSite from a JSON string
sites_site_instance = SitesSite.from_json(json)
# print the JSON string representation of the object
print(SitesSite.to_json())

# convert the object into a dict
sites_site_dict = sites_site_instance.to_dict()
# create an instance of SitesSite from a dict
sites_site_from_dict = SitesSite.from_dict(sites_site_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


