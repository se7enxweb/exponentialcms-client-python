# Price

A price field.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**price** | **float** |  | 
**inc_vat** | **float** |  | 
**ex_vat** | **float** |  | 
**vat_percent** | **float** |  | 
**has_discount** | **bool** | Whether a discount of the reader applies (eZDiscount rules). | 
**discount_percent** | **float** | The reader&#39;s discount in percent; 0 without one. | 
**discount_inc_vat** | **float** | The price with VAT after the reader&#39;s discount. | 
**discount_ex_vat** | **float** | The price without VAT after the reader&#39;s discount. | 

## Example

```python
from exponentialcms_client.models.price import Price

# TODO update the JSON string below
json = "{}"
# create an instance of Price from a JSON string
price_instance = Price.from_json(json)
# print the JSON string representation of the object
print(Price.to_json())

# convert the object into a dict
price_dict = price_instance.to_dict()
# create an instance of Price from a dict
price_from_dict = Price.from_dict(price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


