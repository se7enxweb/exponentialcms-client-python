# RolesAssignment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**content_id** | **int** | The user or user group; null when it is gone. | 
**name** | **str** |  | 
**limitation** | **str** | Subtree or Section; null: the whole site. | 
**limitation_value** | **str** |  | 

## Example

```python
from exponentialcms_client.models.roles_assignment import RolesAssignment

# TODO update the JSON string below
json = "{}"
# create an instance of RolesAssignment from a JSON string
roles_assignment_instance = RolesAssignment.from_json(json)
# print the JSON string representation of the object
print(RolesAssignment.to_json())

# convert the object into a dict
roles_assignment_dict = roles_assignment_instance.to_dict()
# create an instance of RolesAssignment from a dict
roles_assignment_from_dict = RolesAssignment.from_dict(roles_assignment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


