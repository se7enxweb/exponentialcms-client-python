# ObjectsTrash


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**items** | [**List[ObjectsTrashItem]**](ObjectsTrashItem.md) |  | 

## Example

```python
from exponentialcms_client.models.objects_trash import ObjectsTrash

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsTrash from a JSON string
objects_trash_instance = ObjectsTrash.from_json(json)
# print the JSON string representation of the object
print(ObjectsTrash.to_json())

# convert the object into a dict
objects_trash_dict = objects_trash_instance.to_dict()
# create an instance of ObjectsTrash from a dict
objects_trash_from_dict = ObjectsTrash.from_dict(objects_trash_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


