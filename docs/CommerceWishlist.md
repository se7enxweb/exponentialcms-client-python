# CommerceWishlist


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[CommerceWishlistItem]**](CommerceWishlistItem.md) |  | 

## Example

```python
from exponentialcms_client.models.commerce_wishlist import CommerceWishlist

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceWishlist from a JSON string
commerce_wishlist_instance = CommerceWishlist.from_json(json)
# print the JSON string representation of the object
print(CommerceWishlist.to_json())

# convert the object into a dict
commerce_wishlist_dict = commerce_wishlist_instance.to_dict()
# create an instance of CommerceWishlist from a dict
commerce_wishlist_from_dict = CommerceWishlist.from_dict(commerce_wishlist_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


