# SitesSetting


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file** | **str** |  | 
**group** | **str** |  | 
**name** | **str** |  | 
**value** | [**SitesSettingValue**](SitesSettingValue.md) |  | 

## Example

```python
from exponentialcms_client.models.sites_setting import SitesSetting

# TODO update the JSON string below
json = "{}"
# create an instance of SitesSetting from a JSON string
sites_setting_instance = SitesSetting.from_json(json)
# print the JSON string representation of the object
print(SitesSetting.to_json())

# convert the object into a dict
sites_setting_dict = sites_setting_instance.to_dict()
# create an instance of SitesSetting from a dict
sites_setting_from_dict = SitesSetting.from_dict(sites_setting_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


