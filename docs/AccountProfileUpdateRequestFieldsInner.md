# AccountProfileUpdateRequestFieldsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | 
**value** | **str** |  | 

## Example

```python
from exponentialcms_client.models.account_profile_update_request_fields_inner import AccountProfileUpdateRequestFieldsInner

# TODO update the JSON string below
json = "{}"
# create an instance of AccountProfileUpdateRequestFieldsInner from a JSON string
account_profile_update_request_fields_inner_instance = AccountProfileUpdateRequestFieldsInner.from_json(json)
# print the JSON string representation of the object
print(AccountProfileUpdateRequestFieldsInner.to_json())

# convert the object into a dict
account_profile_update_request_fields_inner_dict = account_profile_update_request_fields_inner_instance.to_dict()
# create an instance of AccountProfileUpdateRequestFieldsInner from a dict
account_profile_update_request_fields_inner_from_dict = AccountProfileUpdateRequestFieldsInner.from_dict(account_profile_update_request_fields_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


