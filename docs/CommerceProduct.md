# CommerceProduct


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

## Example

```python
from exponentialcms_client.models.commerce_product import CommerceProduct

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceProduct from a JSON string
commerce_product_instance = CommerceProduct.from_json(json)
# print the JSON string representation of the object
print(CommerceProduct.to_json())

# convert the object into a dict
commerce_product_dict = commerce_product_instance.to_dict()
# create an instance of CommerceProduct from a dict
commerce_product_from_dict = CommerceProduct.from_dict(commerce_product_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


