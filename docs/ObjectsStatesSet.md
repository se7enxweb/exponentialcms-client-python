# ObjectsStatesSet


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**status** | **str** | done; waiting: a workflow of the operation holds it (approval, a later time); cancelled: a workflow refused it. | 
**items** | [**List[ObjectsState]**](ObjectsState.md) | The states after the change. | 

## Example

```python
from exponentialcms_client.models.objects_states_set import ObjectsStatesSet

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsStatesSet from a JSON string
objects_states_set_instance = ObjectsStatesSet.from_json(json)
# print the JSON string representation of the object
print(ObjectsStatesSet.to_json())

# convert the object into a dict
objects_states_set_dict = objects_states_set_instance.to_dict()
# create an instance of ObjectsStatesSet from a dict
objects_states_set_from_dict = ObjectsStatesSet.from_dict(objects_states_set_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


