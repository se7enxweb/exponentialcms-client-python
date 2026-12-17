# CommerceProducts


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**items** | [**List[CommerceProduct]**](CommerceProduct.md) |  | 

## Example

```python
from exponentialcms_client.models.commerce_products import CommerceProducts

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceProducts from a JSON string
commerce_products_instance = CommerceProducts.from_json(json)
# print the JSON string representation of the object
print(CommerceProducts.to_json())

# convert the object into a dict
commerce_products_dict = commerce_products_instance.to_dict()
# create an instance of CommerceProducts from a dict
commerce_products_from_dict = CommerceProducts.from_dict(commerce_products_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


