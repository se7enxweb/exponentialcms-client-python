# UsersGroupRef


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**name** | **str** |  | 

## Example

```python
from exponentialcms_client.models.users_group_ref import UsersGroupRef

# TODO update the JSON string below
json = "{}"
# create an instance of UsersGroupRef from a JSON string
users_group_ref_instance = UsersGroupRef.from_json(json)
# print the JSON string representation of the object
print(UsersGroupRef.to_json())

# convert the object into a dict
users_group_ref_dict = users_group_ref_instance.to_dict()
# create an instance of UsersGroupRef from a dict
users_group_ref_from_dict = UsersGroupRef.from_dict(users_group_ref_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


