# CommerceCheckout


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** | review: the temporary order waits for confirm; placed: the order is complete; payment: a payment gateway takes over; cancelled: the checkout stopped. | 
**order_id** | **int** |  | 
**account** | [**CommerceAccount**](CommerceAccount.md) |  | 
**lines** | [**List[CommerceLine]**](CommerceLine.md) |  | 
**order_items** | [**List[CommerceOrderItem]**](CommerceOrderItem.md) |  | 
**total_inc_vat** | **float** |  | 
**total_ex_vat** | **float** |  | 
**currency** | **str** |  | 
**redirect_url** | **str** | Where the buyer pays, when the gateway gives one. | 
**message** | **str** |  | 

## Example

```python
from exponentialcms_client.models.commerce_checkout import CommerceCheckout

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceCheckout from a JSON string
commerce_checkout_instance = CommerceCheckout.from_json(json)
# print the JSON string representation of the object
print(CommerceCheckout.to_json())

# convert the object into a dict
commerce_checkout_dict = commerce_checkout_instance.to_dict()
# create an instance of CommerceCheckout from a dict
commerce_checkout_from_dict = CommerceCheckout.from_dict(commerce_checkout_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


