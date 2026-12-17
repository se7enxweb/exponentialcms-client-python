# EditorialFormPage

What the edit page adds around the fields in the siteaccess's design: the AdditionalTemplates rendered for the draft, and the stylesheets and scripts they asked for (ezcss_require, ezscript_require), packed as ezjscore packs them.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**locked** | **bool** | Another user holds the edit lock (content.ini [EditLockSettings]): the page shows the lock instead of the form, so a client leaves it to the PHP design. | 
**blocks** | [**List[EditorialFormPageBlocksInner]**](EditorialFormPageBlocksInner.md) |  | 
**stylesheet_files** | **List[str]** | The design stylesheets the blocks require, in order. | 
**script_files** | **List[str]** | The design scripts the blocks require, in order. | 
**stylesheets** | **List[str]** | stylesheetFiles packed: the addresses to link. | 
**scripts** | **List[str]** | scriptFiles packed: the addresses to load. | 

## Example

```python
from exponentialcms_client.models.editorial_form_page import EditorialFormPage

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialFormPage from a JSON string
editorial_form_page_instance = EditorialFormPage.from_json(json)
# print the JSON string representation of the object
print(EditorialFormPage.to_json())

# convert the object into a dict
editorial_form_page_dict = editorial_form_page_instance.to_dict()
# create an instance of EditorialFormPage from a dict
editorial_form_page_from_dict = EditorialFormPage.from_dict(editorial_form_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


