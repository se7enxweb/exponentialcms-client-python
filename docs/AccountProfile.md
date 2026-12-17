# AccountProfile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**var_class** | **str** |  | 
**fields** | [**List[AccountProfileField]**](AccountProfileField.md) |  | 
**avatar_field** | **str** | The image field of the picture; null when the site has none. | 
**avatar** | [**AccountAvatar**](AccountAvatar.md) |  | 

## Example

```python
from exponentialcms_client.models.account_profile import AccountProfile

# TODO update the JSON string below
json = "{}"
# create an instance of AccountProfile from a JSON string
account_profile_instance = AccountProfile.from_json(json)
# print the JSON string representation of the object
print(AccountProfile.to_json())

# convert the object into a dict
account_profile_dict = account_profile_instance.to_dict()
# create an instance of AccountProfile from a dict
account_profile_from_dict = AccountProfile.from_dict(account_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


