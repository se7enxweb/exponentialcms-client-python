# UsersLimitation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** | Subtree or Section. | 
**value** | **str** |  | 

## Example

```python
from exponentialcms_client.models.users_limitation import UsersLimitation

# TODO update the JSON string below
json = "{}"
# create an instance of UsersLimitation from a JSON string
users_limitation_instance = UsersLimitation.from_json(json)
# print the JSON string representation of the object
print(UsersLimitation.to_json())

# convert the object into a dict
users_limitation_dict = users_limitation_instance.to_dict()
# create an instance of UsersLimitation from a dict
users_limitation_from_dict = UsersLimitation.from_dict(users_limitation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


