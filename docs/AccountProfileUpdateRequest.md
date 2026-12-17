# AccountProfileUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fields** | [**List[AccountProfileUpdateRequestFieldsInner]**](AccountProfileUpdateRequestFieldsInner.md) |  | 

## Example

```python
from exponentialcms_client.models.account_profile_update_request import AccountProfileUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AccountProfileUpdateRequest from a JSON string
account_profile_update_request_instance = AccountProfileUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(AccountProfileUpdateRequest.to_json())

# convert the object into a dict
account_profile_update_request_dict = account_profile_update_request_instance.to_dict()
# create an instance of AccountProfileUpdateRequest from a dict
account_profile_update_request_from_dict = AccountProfileUpdateRequest.from_dict(account_profile_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


