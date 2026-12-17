# AccountMe


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The content id of the user. | 
**login** | **str** |  | 
**email** | **str** |  | 
**name** | **str** |  | 
**groups** | [**List[AccountGroup]**](AccountGroup.md) |  | 
**signed_in_with** | **str** |  | 

## Example

```python
from exponentialcms_client.models.account_me import AccountMe

# TODO update the JSON string below
json = "{}"
# create an instance of AccountMe from a JSON string
account_me_instance = AccountMe.from_json(json)
# print the JSON string representation of the object
print(AccountMe.to_json())

# convert the object into a dict
account_me_dict = account_me_instance.to_dict()
# create an instance of AccountMe from a dict
account_me_from_dict = AccountMe.from_dict(account_me_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


