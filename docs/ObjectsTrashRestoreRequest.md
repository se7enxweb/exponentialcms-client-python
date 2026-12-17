# ObjectsTrashRestoreRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**parent_node_id** | **int** | Below this node instead of the original parent (needed when that is gone). | [optional] 

## Example

```python
from exponentialcms_client.models.objects_trash_restore_request import ObjectsTrashRestoreRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsTrashRestoreRequest from a JSON string
objects_trash_restore_request_instance = ObjectsTrashRestoreRequest.from_json(json)
# print the JSON string representation of the object
print(ObjectsTrashRestoreRequest.to_json())

# convert the object into a dict
objects_trash_restore_request_dict = objects_trash_restore_request_instance.to_dict()
# create an instance of ObjectsTrashRestoreRequest from a dict
objects_trash_restore_request_from_dict = ObjectsTrashRestoreRequest.from_dict(objects_trash_restore_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


