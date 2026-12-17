# EditorialForm


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**version** | **int** |  | 
**language** | **str** |  | 
**language_name** | **str** | The language&#39;s international name, as the form&#39;s language line shows it. | 
**initial_language** | **str** |  | 
**object_name** | **str** |  | 
**class_identifier** | **str** |  | 
**class_name** | **str** |  | 
**class_description** | **str** |  | 
**categories** | [**EditorialFormCategories**](EditorialFormCategories.md) |  | 
**additional_templates** | **List[str]** | content.ini [EditSettings] AdditionalTemplates: the templates the form includes before its fields. | 
**form_token** | **str** | The session&#39;s form token (ezxform_token), null without the form token extension. | 
**redirect_after** | **str** | The session&#39;s LastAccessesURI: where the kernel goes after publish or discard. | 
**fields** | [**List[EditorialFormField]**](EditorialFormField.md) |  | 
**page** | [**EditorialFormPage**](EditorialFormPage.md) |  | 

## Example

```python
from exponentialcms_client.models.editorial_form import EditorialForm

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialForm from a JSON string
editorial_form_instance = EditorialForm.from_json(json)
# print the JSON string representation of the object
print(EditorialForm.to_json())

# convert the object into a dict
editorial_form_dict = editorial_form_instance.to_dict()
# create an instance of EditorialForm from a dict
editorial_form_from_dict = EditorialForm.from_dict(editorial_form_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


