# CommerceProductDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**object_id** | **int** |  | 
**parent_node_id** | **int** |  | 
**name** | **str** |  | 
**class_identifier** | **str** |  | 
**url_alias** | **str** |  | 
**published** | **str** |  | 
**price** | [**CommercePrice**](CommercePrice.md) |  | 
**has_options** | **bool** |  | 
**number** | **str** | The product number (attribute product_number). | 
**fields** | **object** | Text, number and rich text fields as plain text, by attribute identifier. | 
**options** | [**List[CommerceOption]**](CommerceOption.md) |  | 

## Example

```python
from exponentialcms_client.models.commerce_product_detail import CommerceProductDetail

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceProductDetail from a JSON string
commerce_product_detail_instance = CommerceProductDetail.from_json(json)
# print the JSON string representation of the object
print(CommerceProductDetail.to_json())

# convert the object into a dict
commerce_product_detail_dict = commerce_product_detail_instance.to_dict()
# create an instance of CommerceProductDetail from a dict
commerce_product_detail_from_dict = CommerceProductDetail.from_dict(commerce_product_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


