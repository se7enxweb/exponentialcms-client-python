# FormsSubmitRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**values** | **object** | Field identifier &#x3D;&gt; value (text, number, boolean, choice id), as the schema of forms.definition says. | 

## Example

```python
from exponentialcms_client.models.forms_submit_request import FormsSubmitRequest

# TODO update the JSON string below
json = "{}"
# create an instance of FormsSubmitRequest from a JSON string
forms_submit_request_instance = FormsSubmitRequest.from_json(json)
# print the JSON string representation of the object
print(FormsSubmitRequest.to_json())

# convert the object into a dict
forms_submit_request_dict = forms_submit_request_instance.to_dict()
# create an instance of FormsSubmitRequest from a dict
forms_submit_request_from_dict = FormsSubmitRequest.from_dict(forms_submit_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


