# AccountSession


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**current** | **bool** | The session this request belongs to. | 
**label** | **str** |  | 
**browser** | **str** |  | 
**os** | **str** |  | 
**device** | **str** |  | 
**method** | **str** | How it signed in. | 
**siteaccess** | **str** |  | 
**ip** | **str** | The address as far as the site keeps it (shortened by default). | 
**country** | **str** |  | 
**created** | **str** | ISO 8601. | 
**last_active** | **str** | ISO 8601. | 
**remember** | **bool** | Kept by Remember me. | 

## Example

```python
from exponentialcms_client.models.account_session import AccountSession

# TODO update the JSON string below
json = "{}"
# create an instance of AccountSession from a JSON string
account_session_instance = AccountSession.from_json(json)
# print the JSON string representation of the object
print(AccountSession.to_json())

# convert the object into a dict
account_session_dict = account_session_instance.to_dict()
# create an instance of AccountSession from a dict
account_session_from_dict = AccountSession.from_dict(account_session_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


