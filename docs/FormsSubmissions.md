# FormsSubmissions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**items** | [**List[FormsSubmission]**](FormsSubmission.md) |  | 

## Example

```python
from exponentialcms_client.models.forms_submissions import FormsSubmissions

# TODO update the JSON string below
json = "{}"
# create an instance of FormsSubmissions from a JSON string
forms_submissions_instance = FormsSubmissions.from_json(json)
# print the JSON string representation of the object
print(FormsSubmissions.to_json())

# convert the object into a dict
forms_submissions_dict = forms_submissions_instance.to_dict()
# create an instance of FormsSubmissions from a dict
forms_submissions_from_dict = FormsSubmissions.from_dict(forms_submissions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


