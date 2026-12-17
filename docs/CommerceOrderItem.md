# CommerceOrderItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | shipping, discount ... | 
**description** | **str** |  | 
**price_inc_vat** | **float** |  | 
**price_ex_vat** | **float** |  | 
**vat_percent** | **float** |  | 

## Example

```python
from exponentialcms_client.models.commerce_order_item import CommerceOrderItem

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceOrderItem from a JSON string
commerce_order_item_instance = CommerceOrderItem.from_json(json)
# print the JSON string representation of the object
print(CommerceOrderItem.to_json())

# convert the object into a dict
commerce_order_item_dict = commerce_order_item_instance.to_dict()
# create an instance of CommerceOrderItem from a dict
commerce_order_item_from_dict = CommerceOrderItem.from_dict(commerce_order_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


