# FormsField


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | 
**name** | **str** |  | 
**type** | **str** | The datatype (ezstring, eztext, ezemail, ezinteger, ezfloat, ezboolean, ezoption ...). | 
**required** | **bool** |  | 
**supported** | **bool** | The API can submit a value for it. | 
**choices** | [**List[FormsChoice]**](FormsChoice.md) |  | 

## Example

```python
from exponentialcms_client.models.forms_field import FormsField

# TODO update the JSON string below
json = "{}"
# create an instance of FormsField from a JSON string
forms_field_instance = FormsField.from_json(json)
# print the JSON string representation of the object
print(FormsField.to_json())

# convert the object into a dict
forms_field_dict = forms_field_instance.to_dict()
# create an instance of FormsField from a dict
forms_field_from_dict = FormsField.from_dict(forms_field_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


