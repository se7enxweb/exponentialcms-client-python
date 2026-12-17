# CommerceVatGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**vat_percent** | **float** |  | 
**total_ex_vat** | **float** |  | 
**total_inc_vat** | **float** |  | 
**vat** | **float** |  | 

## Example

```python
from exponentialcms_client.models.commerce_vat_group import CommerceVatGroup

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceVatGroup from a JSON string
commerce_vat_group_instance = CommerceVatGroup.from_json(json)
# print the JSON string representation of the object
print(CommerceVatGroup.to_json())

# convert the object into a dict
commerce_vat_group_dict = commerce_vat_group_instance.to_dict()
# create an instance of CommerceVatGroup from a dict
commerce_vat_group_from_dict = CommerceVatGroup.from_dict(commerce_vat_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


