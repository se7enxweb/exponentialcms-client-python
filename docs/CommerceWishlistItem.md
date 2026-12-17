# CommerceWishlistItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**object_id** | **int** |  | 
**node_id** | **int** |  | 
**name** | **str** |  | 
**count** | **int** | How many the list keeps of it (the wish list page&#39;s count field). | 
**options** | [**List[CommerceLineOption]**](CommerceLineOption.md) |  | 
**price** | [**CommercePrice**](CommercePrice.md) |  | 

## Example

```python
from exponentialcms_client.models.commerce_wishlist_item import CommerceWishlistItem

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceWishlistItem from a JSON string
commerce_wishlist_item_instance = CommerceWishlistItem.from_json(json)
# print the JSON string representation of the object
print(CommerceWishlistItem.to_json())

# convert the object into a dict
commerce_wishlist_item_dict = commerce_wishlist_item_instance.to_dict()
# create an instance of CommerceWishlistItem from a dict
commerce_wishlist_item_from_dict = CommerceWishlistItem.from_dict(commerce_wishlist_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


