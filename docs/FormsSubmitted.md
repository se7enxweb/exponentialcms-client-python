# FormsSubmitted


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**collection_id** | **int** |  | 
**handling** | **str** |  | 
**mail_sent** | **bool** | The collector&#39;s mail was handed to the mail transport (collect.ini SendEmailList); the submission is stored either way. | 

## Example

```python
from exponentialcms_client.models.forms_submitted import FormsSubmitted

# TODO update the JSON string below
json = "{}"
# create an instance of FormsSubmitted from a JSON string
forms_submitted_instance = FormsSubmitted.from_json(json)
# print the JSON string representation of the object
print(FormsSubmitted.to_json())

# convert the object into a dict
forms_submitted_dict = forms_submitted_instance.to_dict()
# create an instance of FormsSubmitted from a dict
forms_submitted_from_dict = FormsSubmitted.from_dict(forms_submitted_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


