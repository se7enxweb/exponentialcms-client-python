# OptionGroup

A group of a multi-option field (ezmultioption).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**options** | [**List[Option]**](Option.md) |  | 

## Example

```python
from exponentialcms_client.models.option_group import OptionGroup

# TODO update the JSON string below
json = "{}"
# create an instance of OptionGroup from a JSON string
option_group_instance = OptionGroup.from_json(json)
# print the JSON string representation of the object
print(OptionGroup.to_json())

# convert the object into a dict
option_group_dict = option_group_instance.to_dict()
# create an instance of OptionGroup from a dict
option_group_from_dict = OptionGroup.from_dict(option_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


