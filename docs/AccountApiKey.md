# AccountApiKey


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**prefix** | **str** | The visible start of the token (expk_ and the key id), not secret. | 
**scopes** | **List[str]** |  | 
**site_accesses** | **List[str]** |  | 
**status** | **str** |  | 
**created** | **str** |  | 
**expires** | **str** |  | 
**last_used** | **str** |  | 

## Example

```python
from exponentialcms_client.models.account_api_key import AccountApiKey

# TODO update the JSON string below
json = "{}"
# create an instance of AccountApiKey from a JSON string
account_api_key_instance = AccountApiKey.from_json(json)
# print the JSON string representation of the object
print(AccountApiKey.to_json())

# convert the object into a dict
account_api_key_dict = account_api_key_instance.to_dict()
# create an instance of AccountApiKey from a dict
account_api_key_from_dict = AccountApiKey.from_dict(account_api_key_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


