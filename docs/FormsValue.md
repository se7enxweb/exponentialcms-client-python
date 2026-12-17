# FormsValue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | **str** |  | 
**name** | **str** |  | 
**type** | **str** |  | 
**text** | **str** |  | 
**int** | **int** |  | 
**var_float** | **float** |  | 

## Example

```python
from exponentialcms_client.models.forms_value import FormsValue

# TODO update the JSON string below
json = "{}"
# create an instance of FormsValue from a JSON string
forms_value_instance = FormsValue.from_json(json)
# print the JSON string representation of the object
print(FormsValue.to_json())

# convert the object into a dict
forms_value_dict = forms_value_instance.to_dict()
# create an instance of FormsValue from a dict
forms_value_from_dict = FormsValue.from_dict(forms_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


