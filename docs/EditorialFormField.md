# EditorialFormField


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**class_attribute_id** | **int** |  | 
**identifier** | **str** |  | 
**name** | **str** | The class attribute&#39;s name in the site&#39;s locale. | 
**description** | **str** |  | 
**datatype** | **str** |  | 
**category** | **str** | The class attribute&#39;s category (empty: the default one). | 
**required** | **bool** |  | 
**information_collector** | **bool** |  | 
**can_translate** | **bool** |  | 
**grouped_input** | **bool** | The datatype&#39;s edit template has several inputs (a fieldset with a legend). | 
**hidden** | **bool** | graphql.ini hides the field: no value is answered, and a client leaves the form to the PHP design. | 
**data_text** | **str** |  | 
**data_int** | **int** |  | 
**data_float** | **float** |  | 
**account** | [**EditorialFormFieldAccount**](EditorialFormFieldAccount.md) |  | 
**settings** | [**EditorialFormFieldSettings**](EditorialFormFieldSettings.md) |  | 
**state** | **object** | What the datatype&#39;s edit template reads beyond the stored columns (expApiFormFieldState); null: the datatype answers none. | 

## Example

```python
from exponentialcms_client.models.editorial_form_field import EditorialFormField

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialFormField from a JSON string
editorial_form_field_instance = EditorialFormField.from_json(json)
# print the JSON string representation of the object
print(EditorialFormField.to_json())

# convert the object into a dict
editorial_form_field_dict = editorial_form_field_instance.to_dict()
# create an instance of EditorialFormField from a dict
editorial_form_field_from_dict = EditorialFormField.from_dict(editorial_form_field_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


