# UsersField


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | 
**name** | **str** |  | 
**datatype** | **str** |  | 
**value** | **str** |  | 

## Example

```python
from exponentialcms_client.models.users_field import UsersField

# TODO update the JSON string below
json = "{}"
# create an instance of UsersField from a JSON string
users_field_instance = UsersField.from_json(json)
# print the JSON string representation of the object
print(UsersField.to_json())

# convert the object into a dict
users_field_dict = users_field_instance.to_dict()
# create an instance of UsersField from a dict
users_field_from_dict = UsersField.from_dict(users_field_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


