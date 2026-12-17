# RolesDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**assignment_count** | **int** |  | 
**policies** | [**List[RolesPolicy]**](RolesPolicy.md) |  | 

## Example

```python
from exponentialcms_client.models.roles_detail import RolesDetail

# TODO update the JSON string below
json = "{}"
# create an instance of RolesDetail from a JSON string
roles_detail_instance = RolesDetail.from_json(json)
# print the JSON string representation of the object
print(RolesDetail.to_json())

# convert the object into a dict
roles_detail_dict = roles_detail_instance.to_dict()
# create an instance of RolesDetail from a dict
roles_detail_from_dict = RolesDetail.from_dict(roles_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


