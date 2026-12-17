# ObjectsTrashPurgeRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_ids** | **List[int]** |  | 

## Example

```python
from exponentialcms_client.models.objects_trash_purge_request import ObjectsTrashPurgeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsTrashPurgeRequest from a JSON string
objects_trash_purge_request_instance = ObjectsTrashPurgeRequest.from_json(json)
# print the JSON string representation of the object
print(ObjectsTrashPurgeRequest.to_json())

# convert the object into a dict
objects_trash_purge_request_dict = objects_trash_purge_request_instance.to_dict()
# create an instance of ObjectsTrashPurgeRequest from a dict
objects_trash_purge_request_from_dict = ObjectsTrashPurgeRequest.from_dict(objects_trash_purge_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


