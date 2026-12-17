# AccountNewApiKey


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | [**AccountApiKey**](AccountApiKey.md) |  | 
**token** | **str** | The only copy of the token: store it now. | 

## Example

```python
from exponentialcms_client.models.account_new_api_key import AccountNewApiKey

# TODO update the JSON string below
json = "{}"
# create an instance of AccountNewApiKey from a JSON string
account_new_api_key_instance = AccountNewApiKey.from_json(json)
# print the JSON string representation of the object
print(AccountNewApiKey.to_json())

# convert the object into a dict
account_new_api_key_dict = account_new_api_key_instance.to_dict()
# create an instance of AccountNewApiKey from a dict
account_new_api_key_from_dict = AccountNewApiKey.from_dict(account_new_api_key_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


