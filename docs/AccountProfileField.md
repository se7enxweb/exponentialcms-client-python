# AccountProfileField


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | 
**name** | **str** |  | 
**datatype** | **str** |  | 
**value** | **str** | The field as text; an image as the address of its original; null when empty. | 
**editable** | **bool** | accountProfileUpdate may change it ([AccountApiSettings] ProfileFieldList[]). | 

## Example

```python
from exponentialcms_client.models.account_profile_field import AccountProfileField

# TODO update the JSON string below
json = "{}"
# create an instance of AccountProfileField from a JSON string
account_profile_field_instance = AccountProfileField.from_json(json)
# print the JSON string representation of the object
print(AccountProfileField.to_json())

# convert the object into a dict
account_profile_field_dict = account_profile_field_instance.to_dict()
# create an instance of AccountProfileField from a dict
account_profile_field_from_dict = AccountProfileField.from_dict(account_profile_field_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


