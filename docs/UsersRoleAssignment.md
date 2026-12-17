# UsersRoleAssignment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**role_id** | **int** |  | 
**name** | **str** |  | 
**via** | **str** | Assigned to the account itself or to a group above it. | 
**group_id** | **int** | The content object id of that group. | 
**group_name** | **str** |  | 
**limitation** | [**UsersLimitation**](UsersLimitation.md) |  | 

## Example

```python
from exponentialcms_client.models.users_role_assignment import UsersRoleAssignment

# TODO update the JSON string below
json = "{}"
# create an instance of UsersRoleAssignment from a JSON string
users_role_assignment_instance = UsersRoleAssignment.from_json(json)
# print the JSON string representation of the object
print(UsersRoleAssignment.to_json())

# convert the object into a dict
users_role_assignment_dict = users_role_assignment_instance.to_dict()
# create an instance of UsersRoleAssignment from a dict
users_role_assignment_from_dict = UsersRoleAssignment.from_dict(users_role_assignment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


