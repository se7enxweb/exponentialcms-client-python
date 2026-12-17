# ObjectsDraftRelations


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**version** | **int** |  | 
**changed** | **List[int]** | The ids added or removed. | 
**skipped** | **List[int]** | Ids left as they were: the object itself, a relation the draft has already (add), or one it does not have (remove). | 
**items** | [**List[ObjectsRelation]**](ObjectsRelation.md) | The draft&#39;s relations after the change (out), those the requester may read. | 

## Example

```python
from exponentialcms_client.models.objects_draft_relations import ObjectsDraftRelations

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsDraftRelations from a JSON string
objects_draft_relations_instance = ObjectsDraftRelations.from_json(json)
# print the JSON string representation of the object
print(ObjectsDraftRelations.to_json())

# convert the object into a dict
objects_draft_relations_dict = objects_draft_relations_instance.to_dict()
# create an instance of ObjectsDraftRelations from a dict
objects_draft_relations_from_dict = ObjectsDraftRelations.from_dict(objects_draft_relations_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


