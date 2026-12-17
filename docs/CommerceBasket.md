# CommerceBasket


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token** | **str** | Only from commerce.basket.create for an anonymous client: send it back in the header X-Exponential-Basket. | 
**currency** | **str** |  | 
**lines** | [**List[CommerceLine]**](CommerceLine.md) |  | 
**vat** | [**List[CommerceVatGroup]**](CommerceVatGroup.md) |  | 
**totals** | [**CommerceTotals**](CommerceTotals.md) |  | 
**vat_known** | **bool** | The VAT is known (a dynamic VAT needs the buyer&#39;s country). | 
**checkout_order_id** | **int** | The temporary order of a running checkout. | 

## Example

```python
from exponentialcms_client.models.commerce_basket import CommerceBasket

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceBasket from a JSON string
commerce_basket_instance = CommerceBasket.from_json(json)
# print the JSON string representation of the object
print(CommerceBasket.to_json())

# convert the object into a dict
commerce_basket_dict = commerce_basket_instance.to_dict()
# create an instance of CommerceBasket from a dict
commerce_basket_from_dict = CommerceBasket.from_dict(commerce_basket_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


