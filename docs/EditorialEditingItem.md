# EditorialEditingItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **int** |  | 
**language** | **str** |  | 
**creator_id** | **int** |  | 
**mine** | **bool** |  | 
**modified** | **str** | ISO 8601: the last change of the draft. | 

## Example

```python
from exponentialcms_client.models.editorial_editing_item import EditorialEditingItem

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialEditingItem from a JSON string
editorial_editing_item_instance = EditorialEditingItem.from_json(json)
# print the JSON string representation of the object
print(EditorialEditingItem.to_json())

# convert the object into a dict
editorial_editing_item_dict = editorial_editing_item_instance.to_dict()
# create an instance of EditorialEditingItem from a dict
editorial_editing_item_from_dict = EditorialEditingItem.from_dict(editorial_editing_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


