# UsersGroups


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**root_node_id** | **int** |  | 
**items** | [**List[UsersGroup]**](UsersGroup.md) |  | 

## Example

```python
from exponentialcms_client.models.users_groups import UsersGroups

# TODO update the JSON string below
json = "{}"
# create an instance of UsersGroups from a JSON string
users_groups_instance = UsersGroups.from_json(json)
# print the JSON string representation of the object
print(UsersGroups.to_json())

# convert the object into a dict
users_groups_dict = users_groups_instance.to_dict()
# create an instance of UsersGroups from a dict
users_groups_from_dict = UsersGroups.from_dict(users_groups_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


