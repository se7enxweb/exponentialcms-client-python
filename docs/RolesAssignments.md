# RolesAssignments


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**role_id** | **int** |  | 
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**items** | [**List[RolesAssignment]**](RolesAssignment.md) |  | 

## Example

```python
from exponentialcms_client.models.roles_assignments import RolesAssignments

# TODO update the JSON string below
json = "{}"
# create an instance of RolesAssignments from a JSON string
roles_assignments_instance = RolesAssignments.from_json(json)
# print the JSON string representation of the object
print(RolesAssignments.to_json())

# convert the object into a dict
roles_assignments_dict = roles_assignments_instance.to_dict()
# create an instance of RolesAssignments from a dict
roles_assignments_from_dict = RolesAssignments.from_dict(roles_assignments_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


