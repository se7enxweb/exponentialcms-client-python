# ObjectsRestored


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**status** | **str** | done; waiting: a workflow of the operation holds it (approval, a later time); cancelled: a workflow refused it. | 
**main_node_id** | **int** |  | 

## Example

```python
from exponentialcms_client.models.objects_restored import ObjectsRestored

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsRestored from a JSON string
objects_restored_instance = ObjectsRestored.from_json(json)
# print the JSON string representation of the object
print(ObjectsRestored.to_json())

# convert the object into a dict
objects_restored_dict = objects_restored_instance.to_dict()
# create an instance of ObjectsRestored from a dict
objects_restored_from_dict = ObjectsRestored.from_dict(objects_restored_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


