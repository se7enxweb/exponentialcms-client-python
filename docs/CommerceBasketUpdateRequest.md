# CommerceBasketUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**quantity** | **int** |  | [optional] 
**options** | **object** | Option attribute id &#x3D;&gt; choice id (ezoption, ezmultioption: choice ids by group). | [optional] 

## Example

```python
from exponentialcms_client.models.commerce_basket_update_request import CommerceBasketUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceBasketUpdateRequest from a JSON string
commerce_basket_update_request_instance = CommerceBasketUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(CommerceBasketUpdateRequest.to_json())

# convert the object into a dict
commerce_basket_update_request_dict = commerce_basket_update_request_instance.to_dict()
# create an instance of CommerceBasketUpdateRequest from a dict
commerce_basket_update_request_from_dict = CommerceBasketUpdateRequest.from_dict(commerce_basket_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


