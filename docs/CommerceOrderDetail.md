# CommerceOrderDetail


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
**lines** | [**List[CommerceLine]**](CommerceLine.md) |  | 
**order_items** | [**List[CommerceOrderItem]**](CommerceOrderItem.md) |  | 
**history** | [**List[CommerceStatusChange]**](CommerceStatusChange.md) | The status changes, newest first. | 

## Example

```python
from exponentialcms_client.models.commerce_order_detail import CommerceOrderDetail

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceOrderDetail from a JSON string
commerce_order_detail_instance = CommerceOrderDetail.from_json(json)
# print the JSON string representation of the object
print(CommerceOrderDetail.to_json())

# convert the object into a dict
commerce_order_detail_dict = commerce_order_detail_instance.to_dict()
# create an instance of CommerceOrderDetail from a dict
commerce_order_detail_from_dict = CommerceOrderDetail.from_dict(commerce_order_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


