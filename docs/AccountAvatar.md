# AccountAvatar


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**width** | **int** |  | 
**height** | **int** |  | 
**mime_type** | **str** |  | 
**alternative_text** | **str** |  | 

## Example

```python
from exponentialcms_client.models.account_avatar import AccountAvatar

# TODO update the JSON string below
json = "{}"
# create an instance of AccountAvatar from a JSON string
account_avatar_instance = AccountAvatar.from_json(json)
# print the JSON string representation of the object
print(AccountAvatar.to_json())

# convert the object into a dict
account_avatar_dict = account_avatar_instance.to_dict()
# create an instance of AccountAvatar from a dict
account_avatar_from_dict = AccountAvatar.from_dict(account_avatar_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


