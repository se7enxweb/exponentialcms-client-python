# AccountRevokedSessions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**revoked** | **int** | How many sessions were ended. | 

## Example

```python
from exponentialcms_client.models.account_revoked_sessions import AccountRevokedSessions

# TODO update the JSON string below
json = "{}"
# create an instance of AccountRevokedSessions from a JSON string
account_revoked_sessions_instance = AccountRevokedSessions.from_json(json)
# print the JSON string representation of the object
print(AccountRevokedSessions.to_json())

# convert the object into a dict
account_revoked_sessions_dict = account_revoked_sessions_instance.to_dict()
# create an instance of AccountRevokedSessions from a dict
account_revoked_sessions_from_dict = AccountRevokedSessions.from_dict(account_revoked_sessions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


