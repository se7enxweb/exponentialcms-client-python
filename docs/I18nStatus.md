# I18nStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content_id** | **int** |  | 
**main_language** | **str** |  | 
**always_available** | **bool** | Shown in its main language where a translation is missing. | 
**translations** | [**List[I18nTranslation]**](I18nTranslation.md) |  | 
**missing** | **List[str]** | Languages of the siteaccess without a translation. | 

## Example

```python
from exponentialcms_client.models.i18n_status import I18nStatus

# TODO update the JSON string below
json = "{}"
# create an instance of I18nStatus from a JSON string
i18n_status_instance = I18nStatus.from_json(json)
# print the JSON string representation of the object
print(I18nStatus.to_json())

# convert the object into a dict
i18n_status_dict = i18n_status_instance.to_dict()
# create an instance of I18nStatus from a dict
i18n_status_from_dict = I18nStatus.from_dict(i18n_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


