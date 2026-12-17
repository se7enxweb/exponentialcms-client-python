# CommerceOptionGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**choices** | [**List[CommerceChoice]**](CommerceChoice.md) |  | 

## Example

```python
from exponentialcms_client.models.commerce_option_group import CommerceOptionGroup

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceOptionGroup from a JSON string
commerce_option_group_instance = CommerceOptionGroup.from_json(json)
# print the JSON string representation of the object
print(CommerceOptionGroup.to_json())

# convert the object into a dict
commerce_option_group_dict = commerce_option_group_instance.to_dict()
# create an instance of CommerceOptionGroup from a dict
commerce_option_group_from_dict = CommerceOptionGroup.from_dict(commerce_option_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


