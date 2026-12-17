# AccountApiKeysCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**scopes** | **List[str]** |  | 
**days** | **int** | One of expiryDays; 0: never expires, where offered. | 
**site_accesses** | **List[str]** |  | [optional] 

## Example

```python
from exponentialcms_client.models.account_api_keys_create_request import AccountApiKeysCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AccountApiKeysCreateRequest from a JSON string
account_api_keys_create_request_instance = AccountApiKeysCreateRequest.from_json(json)
# print the JSON string representation of the object
print(AccountApiKeysCreateRequest.to_json())

# convert the object into a dict
account_api_keys_create_request_dict = account_api_keys_create_request_instance.to_dict()
# create an instance of AccountApiKeysCreateRequest from a dict
account_api_keys_create_request_from_dict = AccountApiKeysCreateRequest.from_dict(account_api_keys_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


