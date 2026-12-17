# ObjectsRelations


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**items** | [**List[ObjectsRelation]**](ObjectsRelation.md) |  | 

## Example

```python
from exponentialcms_client.models.objects_relations import ObjectsRelations

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsRelations from a JSON string
objects_relations_instance = ObjectsRelations.from_json(json)
# print the JSON string representation of the object
print(ObjectsRelations.to_json())

# convert the object into a dict
objects_relations_dict = objects_relations_instance.to_dict()
# create an instance of ObjectsRelations from a dict
objects_relations_from_dict = ObjectsRelations.from_dict(objects_relations_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


