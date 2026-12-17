# FormsSubmission


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**created** | **str** |  | 
**modified** | **str** |  | 
**creator_id** | **int** | The user who submitted it (the anonymous user for an anonymous submission). | 
**values** | [**List[FormsValue]**](FormsValue.md) |  | 

## Example

```python
from exponentialcms_client.models.forms_submission import FormsSubmission

# TODO update the JSON string below
json = "{}"
# create an instance of FormsSubmission from a JSON string
forms_submission_instance = FormsSubmission.from_json(json)
# print the JSON string representation of the object
print(FormsSubmission.to_json())

# convert the object into a dict
forms_submission_dict = forms_submission_instance.to_dict()
# create an instance of FormsSubmission from a dict
forms_submission_from_dict = FormsSubmission.from_dict(forms_submission_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


