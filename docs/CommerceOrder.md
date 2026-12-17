# CommerceOrder


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**order_nr** | **int** |  | 
**created** | **str** |  | 
**status** | **str** |  | 
**status_modified** | **str** |  | 
**archived** | **bool** |  | 
**currency** | **str** |  | 
**total_inc_vat** | **float** |  | 
**total_ex_vat** | **float** |  | 

## Example

```python
from exponentialcms_client.models.commerce_order import CommerceOrder

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceOrder from a JSON string
commerce_order_instance = CommerceOrder.from_json(json)
# print the JSON string representation of the object
print(CommerceOrder.to_json())

# convert the object into a dict
commerce_order_dict = commerce_order_instance.to_dict()
# create an instance of CommerceOrder from a dict
commerce_order_from_dict = CommerceOrder.from_dict(commerce_order_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


