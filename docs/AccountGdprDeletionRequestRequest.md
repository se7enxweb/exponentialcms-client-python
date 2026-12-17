# AccountGdprDeletionRequestRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**current_password** | **str** |  | 
**confirm_login** | **str** | The login of the account, typed again. | 

## Example

```python
from exponentialcms_client.models.account_gdpr_deletion_request_request import AccountGdprDeletionRequestRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AccountGdprDeletionRequestRequest from a JSON string
account_gdpr_deletion_request_request_instance = AccountGdprDeletionRequestRequest.from_json(json)
# print the JSON string representation of the object
print(AccountGdprDeletionRequestRequest.to_json())

# convert the object into a dict
account_gdpr_deletion_request_request_dict = account_gdpr_deletion_request_request_instance.to_dict()
# create an instance of AccountGdprDeletionRequestRequest from a dict
account_gdpr_deletion_request_request_from_dict = AccountGdprDeletionRequestRequest.from_dict(account_gdpr_deletion_request_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


