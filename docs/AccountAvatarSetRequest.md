# AccountAvatarSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The file name. | 
**data** | **str** | The file, base64; at most [AccountApiSettings] AvatarMaxBytes. | 
**alternative_text** | **str** |  | [optional] 

## Example

```python
from exponentialcms_client.models.account_avatar_set_request import AccountAvatarSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AccountAvatarSetRequest from a JSON string
account_avatar_set_request_instance = AccountAvatarSetRequest.from_json(json)
# print the JSON string representation of the object
print(AccountAvatarSetRequest.to_json())

# convert the object into a dict
account_avatar_set_request_dict = account_avatar_set_request_instance.to_dict()
# create an instance of AccountAvatarSetRequest from a dict
account_avatar_set_request_from_dict = AccountAvatarSetRequest.from_dict(account_avatar_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


