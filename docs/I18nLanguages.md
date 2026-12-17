# I18nLanguages


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**siteaccess** | **str** |  | 
**fallback** | [**List[I18nLanguage]**](I18nLanguage.md) | SiteLanguageList[]: the first is the main language of the siteaccess, then the order missing translations fall back through. | 
**show_untranslated** | **bool** | Content in none of these languages is shown in its own main language. | 
**all** | [**List[I18nLanguage]**](I18nLanguage.md) | Every content language of the installation. | 

## Example

```python
from exponentialcms_client.models.i18n_languages import I18nLanguages

# TODO update the JSON string below
json = "{}"
# create an instance of I18nLanguages from a JSON string
i18n_languages_instance = I18nLanguages.from_json(json)
# print the JSON string representation of the object
print(I18nLanguages.to_json())

# convert the object into a dict
i18n_languages_dict = i18n_languages_instance.to_dict()
# create an instance of I18nLanguages from a dict
i18n_languages_from_dict = I18nLanguages.from_dict(i18n_languages_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


