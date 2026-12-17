# CommerceOrders


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**items** | [**List[CommerceOrder]**](CommerceOrder.md) |  | 

## Example

```python
from exponentialcms_client.models.commerce_orders import CommerceOrders

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceOrders from a JSON string
commerce_orders_instance = CommerceOrders.from_json(json)
# print the JSON string representation of the object
print(CommerceOrders.to_json())

# convert the object into a dict
commerce_orders_dict = commerce_orders_instance.to_dict()
# create an instance of CommerceOrders from a dict
commerce_orders_from_dict = CommerceOrders.from_dict(commerce_orders_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


