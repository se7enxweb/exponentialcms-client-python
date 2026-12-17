# RolesLimitation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** | Class, Section, Subtree, Node, Owner, Language ... | 
**values** | **List[str]** |  | 

## Example

```python
from exponentialcms_client.models.roles_limitation import RolesLimitation

# TODO update the JSON string below
json = "{}"
# create an instance of RolesLimitation from a JSON string
roles_limitation_instance = RolesLimitation.from_json(json)
# print the JSON string representation of the object
print(RolesLimitation.to_json())

# convert the object into a dict
roles_limitation_dict = roles_limitation_instance.to_dict()
# create an instance of RolesLimitation from a dict
roles_limitation_from_dict = RolesLimitation.from_dict(roles_limitation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


