# ObjectsTrashItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**main_node_id** | **int** |  | 
**name** | **str** |  | 
**class_identifier** | **str** |  | 
**node_id** | **int** |  | 
**trashed** | **str** |  | 
**original_parent_node_id** | **int** |  | 
**original_path** | **str** | Where it was: the path of its parent then. | 

## Example

```python
from exponentialcms_client.models.objects_trash_item import ObjectsTrashItem

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsTrashItem from a JSON string
objects_trash_item_instance = ObjectsTrashItem.from_json(json)
# print the JSON string representation of the object
print(ObjectsTrashItem.to_json())

# convert the object into a dict
objects_trash_item_dict = objects_trash_item_instance.to_dict()
# create an instance of ObjectsTrashItem from a dict
objects_trash_item_from_dict = ObjectsTrashItem.from_dict(objects_trash_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


