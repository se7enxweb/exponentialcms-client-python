# CommerceLineOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**value** | **str** |  | 
**additional_price** | **float** |  | 

## Example

```python
from exponentialcms_client.models.commerce_line_option import CommerceLineOption

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceLineOption from a JSON string
commerce_line_option_instance = CommerceLineOption.from_json(json)
# print the JSON string representation of the object
print(CommerceLineOption.to_json())

# convert the object into a dict
commerce_line_option_dict = commerce_line_option_instance.to_dict()
# create an instance of CommerceLineOption from a dict
commerce_line_option_from_dict = CommerceLineOption.from_dict(commerce_line_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


