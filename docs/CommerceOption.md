# CommerceOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attribute_id** | **int** |  | 
**identifier** | **str** |  | 
**type** | **str** |  | 
**groups** | [**List[CommerceOptionGroup]**](CommerceOptionGroup.md) |  | 

## Example

```python
from exponentialcms_client.models.commerce_option import CommerceOption

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceOption from a JSON string
commerce_option_instance = CommerceOption.from_json(json)
# print the JSON string representation of the object
print(CommerceOption.to_json())

# convert the object into a dict
commerce_option_dict = commerce_option_instance.to_dict()
# create an instance of CommerceOption from a dict
commerce_option_from_dict = CommerceOption.from_dict(commerce_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


