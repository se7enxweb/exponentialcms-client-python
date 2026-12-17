# AccountEmailChangeRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**current_password** | **str** |  | 
**new_email** | **str** |  | 

## Example

```python
from exponentialcms_client.models.account_email_change_request import AccountEmailChangeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AccountEmailChangeRequest from a JSON string
account_email_change_request_instance = AccountEmailChangeRequest.from_json(json)
# print the JSON string representation of the object
print(AccountEmailChangeRequest.to_json())

# convert the object into a dict
account_email_change_request_dict = account_email_change_request_instance.to_dict()
# create an instance of AccountEmailChangeRequest from a dict
account_email_change_request_from_dict = AccountEmailChangeRequest.from_dict(account_email_change_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


