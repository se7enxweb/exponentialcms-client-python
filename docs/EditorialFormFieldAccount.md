# EditorialFormFieldAccount

ezuser: the login, the e-mail and whether the login is stored; never a password.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**login** | **str** |  | [optional] 
**email** | **str** |  | [optional] 
**has_stored_login** | **bool** |  | [optional] 

## Example

```python
from exponentialcms_client.models.editorial_form_field_account import EditorialFormFieldAccount

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialFormFieldAccount from a JSON string
editorial_form_field_account_instance = EditorialFormFieldAccount.from_json(json)
# print the JSON string representation of the object
print(EditorialFormFieldAccount.to_json())

# convert the object into a dict
editorial_form_field_account_dict = editorial_form_field_account_instance.to_dict()
# create an instance of EditorialFormFieldAccount from a dict
editorial_form_field_account_from_dict = EditorialFormFieldAccount.from_dict(editorial_form_field_account_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


