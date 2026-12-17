# ObjectsRelationsAddRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_ids** | **List[int]** |  | 

## Example

```python
from exponentialcms_client.models.objects_relations_add_request import ObjectsRelationsAddRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsRelationsAddRequest from a JSON string
objects_relations_add_request_instance = ObjectsRelationsAddRequest.from_json(json)
# print the JSON string representation of the object
print(ObjectsRelationsAddRequest.to_json())

# convert the object into a dict
objects_relations_add_request_dict = objects_relations_add_request_instance.to_dict()
# create an instance of ObjectsRelationsAddRequest from a dict
objects_relations_add_request_from_dict = ObjectsRelationsAddRequest.from_dict(objects_relations_add_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


