# RolesRole


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**policy_count** | **int** |  | 
**assignment_count** | **int** |  | 

## Example

```python
from exponentialcms_client.models.roles_role import RolesRole

# TODO update the JSON string below
json = "{}"
# create an instance of RolesRole from a JSON string
roles_role_instance = RolesRole.from_json(json)
# print the JSON string representation of the object
print(RolesRole.to_json())

# convert the object into a dict
roles_role_dict = roles_role_instance.to_dict()
# create an instance of RolesRole from a dict
roles_role_from_dict = RolesRole.from_dict(roles_role_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


