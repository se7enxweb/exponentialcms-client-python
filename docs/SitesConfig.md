# SitesConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**settings** | [**List[SitesSetting]**](SitesSetting.md) |  | 

## Example

```python
from exponentialcms_client.models.sites_config import SitesConfig

# TODO update the JSON string below
json = "{}"
# create an instance of SitesConfig from a JSON string
sites_config_instance = SitesConfig.from_json(json)
# print the JSON string representation of the object
print(SitesConfig.to_json())

# convert the object into a dict
sites_config_dict = sites_config_instance.to_dict()
# create an instance of SitesConfig from a dict
sites_config_from_dict = SitesConfig.from_dict(sites_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


