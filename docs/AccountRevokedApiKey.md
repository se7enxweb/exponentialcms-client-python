# AccountRevokedApiKey


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**revoked** | **bool** | false when it was revoked before. | 
**key** | [**AccountApiKey**](AccountApiKey.md) |  | 

## Example

```python
from exponentialcms_client.models.account_revoked_api_key import AccountRevokedApiKey

# TODO update the JSON string below
json = "{}"
# create an instance of AccountRevokedApiKey from a JSON string
account_revoked_api_key_instance = AccountRevokedApiKey.from_json(json)
# print the JSON string representation of the object
print(AccountRevokedApiKey.to_json())

# convert the object into a dict
account_revoked_api_key_dict = account_revoked_api_key_instance.to_dict()
# create an instance of AccountRevokedApiKey from a dict
account_revoked_api_key_from_dict = AccountRevokedApiKey.from_dict(account_revoked_api_key_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


