# AccountPreferencesSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**value** | **str** |  | 

## Example

```python
from exponentialcms_client.models.account_preferences_set_request import AccountPreferencesSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AccountPreferencesSetRequest from a JSON string
account_preferences_set_request_instance = AccountPreferencesSetRequest.from_json(json)
# print the JSON string representation of the object
print(AccountPreferencesSetRequest.to_json())

# convert the object into a dict
account_preferences_set_request_dict = account_preferences_set_request_instance.to_dict()
# create an instance of AccountPreferencesSetRequest from a dict
account_preferences_set_request_from_dict = AccountPreferencesSetRequest.from_dict(account_preferences_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


