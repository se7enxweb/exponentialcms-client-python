# UsersGroupRole


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**role_id** | **int** |  | 
**name** | **str** |  | 
**limitation** | [**UsersLimitation**](UsersLimitation.md) |  | 

## Example

```python
from exponentialcms_client.models.users_group_role import UsersGroupRole

# TODO update the JSON string below
json = "{}"
# create an instance of UsersGroupRole from a JSON string
users_group_role_instance = UsersGroupRole.from_json(json)
# print the JSON string representation of the object
print(UsersGroupRole.to_json())

# convert the object into a dict
users_group_role_dict = users_group_role_instance.to_dict()
# create an instance of UsersGroupRole from a dict
users_group_role_from_dict = UsersGroupRole.from_dict(users_group_role_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


