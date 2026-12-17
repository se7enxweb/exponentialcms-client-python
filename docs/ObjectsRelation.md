# ObjectsRelation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**main_node_id** | **int** |  | 
**name** | **str** |  | 
**class_identifier** | **str** |  | 
**direction** | **str** | out: this object relates to it; in: it relates to this object. | 
**kinds** | **List[str]** |  | 
**attribute** | **str** | The attribute of an attribute relation (on the relating object). | 

## Example

```python
from exponentialcms_client.models.objects_relation import ObjectsRelation

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsRelation from a JSON string
objects_relation_instance = ObjectsRelation.from_json(json)
# print the JSON string representation of the object
print(ObjectsRelation.to_json())

# convert the object into a dict
objects_relation_dict = objects_relation_instance.to_dict()
# create an instance of ObjectsRelation from a dict
objects_relation_from_dict = ObjectsRelation.from_dict(objects_relation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


