# AccountPasswordChangeRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**current_password** | **str** |  | 
**new_password** | **str** |  | 

## Example

```python
from exponentialcms_client.models.account_password_change_request import AccountPasswordChangeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AccountPasswordChangeRequest from a JSON string
account_password_change_request_instance = AccountPasswordChangeRequest.from_json(json)
# print the JSON string representation of the object
print(AccountPasswordChangeRequest.to_json())

# convert the object into a dict
account_password_change_request_dict = account_password_change_request_instance.to_dict()
# create an instance of AccountPasswordChangeRequest from a dict
account_password_change_request_from_dict = AccountPasswordChangeRequest.from_dict(account_password_change_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


