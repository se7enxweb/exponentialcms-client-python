# RolesList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[RolesRole]**](RolesRole.md) |  | 

## Example

```python
from exponentialcms_client.models.roles_list import RolesList

# TODO update the JSON string below
json = "{}"
# create an instance of RolesList from a JSON string
roles_list_instance = RolesList.from_json(json)
# print the JSON string representation of the object
print(RolesList.to_json())

# convert the object into a dict
roles_list_dict = roles_list_instance.to_dict()
# create an instance of RolesList from a dict
roles_list_from_dict = RolesList.from_dict(roles_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


