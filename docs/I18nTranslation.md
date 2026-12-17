# I18nTranslation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**locale** | **str** |  | 
**name** | **str** | The content name in this language. | 
**main** | **bool** |  | 
**modified** | **str** | ISO 8601: the last edit of this translation. | 
**outdated** | **bool** | The main language was edited after this translation. | 

## Example

```python
from exponentialcms_client.models.i18n_translation import I18nTranslation

# TODO update the JSON string below
json = "{}"
# create an instance of I18nTranslation from a JSON string
i18n_translation_instance = I18nTranslation.from_json(json)
# print the JSON string representation of the object
print(I18nTranslation.to_json())

# convert the object into a dict
i18n_translation_dict = i18n_translation_instance.to_dict()
# create an instance of I18nTranslation from a dict
i18n_translation_from_dict = I18nTranslation.from_dict(i18n_translation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


