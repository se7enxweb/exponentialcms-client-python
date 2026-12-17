# RolesPolicy


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**module** | **str** | * for every module. | 
**function** | **str** | * for every function. | 
**limitations** | [**List[RolesLimitation]**](RolesLimitation.md) | Empty: no limitation. | 

## Example

```python
from exponentialcms_client.models.roles_policy import RolesPolicy

# TODO update the JSON string below
json = "{}"
# create an instance of RolesPolicy from a JSON string
roles_policy_instance = RolesPolicy.from_json(json)
# print the JSON string representation of the object
print(RolesPolicy.to_json())

# convert the object into a dict
roles_policy_dict = roles_policy_instance.to_dict()
# create an instance of RolesPolicy from a dict
roles_policy_from_dict = RolesPolicy.from_dict(roles_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


