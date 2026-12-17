# CommerceWishlistAddRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**options** | **object** | Option attribute id &#x3D;&gt; choice id (ezoption, ezmultioption: choice ids by group). | [optional] 

## Example

```python
from exponentialcms_client.models.commerce_wishlist_add_request import CommerceWishlistAddRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceWishlistAddRequest from a JSON string
commerce_wishlist_add_request_instance = CommerceWishlistAddRequest.from_json(json)
# print the JSON string representation of the object
print(CommerceWishlistAddRequest.to_json())

# convert the object into a dict
commerce_wishlist_add_request_dict = commerce_wishlist_add_request_instance.to_dict()
# create an instance of CommerceWishlistAddRequest from a dict
commerce_wishlist_add_request_from_dict = CommerceWishlistAddRequest.from_dict(commerce_wishlist_add_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


