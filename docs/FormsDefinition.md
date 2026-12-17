# FormsDefinition


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**object_id** | **int** |  | 
**name** | **str** |  | 
**class_identifier** | **str** |  | 
**collector_type** | **str** | collect.ini: feedback, poll, form ... | 
**anonymous** | **bool** | Anonymous users may submit it. | 
**handling** | **str** | unique: one submission per user; overwrite: a new one replaces it. | 
**api_submittable** | **bool** | false: a required field of the form is hidden by graphql.ini (HiddenFieldList[], HiddenDatatypeList[]), so the API cannot submit it; formsSubmit answers 409 not_api_submittable. | 
**fields** | [**List[FormsField]**](FormsField.md) |  | 
**var_schema** | **object** | The JSON Schema (draft 2020-12) of the values of a submission. | 

## Example

```python
from exponentialcms_client.models.forms_definition import FormsDefinition

# TODO update the JSON string below
json = "{}"
# create an instance of FormsDefinition from a JSON string
forms_definition_instance = FormsDefinition.from_json(json)
# print the JSON string representation of the object
print(FormsDefinition.to_json())

# convert the object into a dict
forms_definition_dict = forms_definition_instance.to_dict()
# create an instance of FormsDefinition from a dict
forms_definition_from_dict = FormsDefinition.from_dict(forms_definition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


