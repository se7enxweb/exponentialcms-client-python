# CommercePrice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency** | **str** |  | 
**price** | **float** | The price as entered. | 
**inc_vat** | **float** |  | 
**ex_vat** | **float** |  | 
**vat_percent** | **float** |  | 
**vat_included** | **bool** | The entered price includes VAT. | 
**discount_percent** | **float** |  | 
**discount_inc_vat** | **float** |  | 
**discount_ex_vat** | **float** |  | 
**has_discount** | **bool** |  | 
**in_currency** | [**CommerceMoney**](CommerceMoney.md) |  | 

## Example

```python
from exponentialcms_client.models.commerce_price import CommercePrice

# TODO update the JSON string below
json = "{}"
# create an instance of CommercePrice from a JSON string
commerce_price_instance = CommercePrice.from_json(json)
# print the JSON string representation of the object
print(CommercePrice.to_json())

# convert the object into a dict
commerce_price_dict = commerce_price_instance.to_dict()
# create an instance of CommercePrice from a dict
commerce_price_from_dict = CommercePrice.from_dict(commerce_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


