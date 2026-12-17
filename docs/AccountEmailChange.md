# AccountEmailChange


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** | pending_confirmation: the link went to the new address; the account keeps its address until it is followed. | 
**email** | **str** | The new address, masked. | 

## Example

```python
from exponentialcms_client.models.account_email_change import AccountEmailChange

# TODO update the JSON string below
json = "{}"
# create an instance of AccountEmailChange from a JSON string
account_email_change_instance = AccountEmailChange.from_json(json)
# print the JSON string representation of the object
print(AccountEmailChange.to_json())

# convert the object into a dict
account_email_change_dict = account_email_change_instance.to_dict()
# create an instance of AccountEmailChange from a dict
account_email_change_from_dict = AccountEmailChange.from_dict(account_email_change_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


