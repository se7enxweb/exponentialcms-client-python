# AccountSessions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[AccountSession]**](AccountSession.md) |  | 

## Example

```python
from exponentialcms_client.models.account_sessions import AccountSessions

# TODO update the JSON string below
json = "{}"
# create an instance of AccountSessions from a JSON string
account_sessions_instance = AccountSessions.from_json(json)
# print the JSON string representation of the object
print(AccountSessions.to_json())

# convert the object into a dict
account_sessions_dict = account_sessions_instance.to_dict()
# create an instance of AccountSessions from a dict
account_sessions_from_dict = AccountSessions.from_dict(account_sessions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


