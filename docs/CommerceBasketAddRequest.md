# CommerceBasketAddRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** | The product&#39;s node. | 
**quantity** | **int** |  | [optional] [default to 1]
**options** | **object** | Option attribute id &#x3D;&gt; choice id (ezoption, ezmultioption: choice ids by group). | [optional] 

## Example

```python
from exponentialcms_client.models.commerce_basket_add_request import CommerceBasketAddRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceBasketAddRequest from a JSON string
commerce_basket_add_request_instance = CommerceBasketAddRequest.from_json(json)
# print the JSON string representation of the object
print(CommerceBasketAddRequest.to_json())

# convert the object into a dict
commerce_basket_add_request_dict = commerce_basket_add_request_instance.to_dict()
# create an instance of CommerceBasketAddRequest from a dict
commerce_basket_add_request_from_dict = CommerceBasketAddRequest.from_dict(commerce_basket_add_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


