# ObjectsStates


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**items** | [**List[ObjectsState]**](ObjectsState.md) |  | 

## Example

```python
from exponentialcms_client.models.objects_states import ObjectsStates

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsStates from a JSON string
objects_states_instance = ObjectsStates.from_json(json)
# print the JSON string representation of the object
print(ObjectsStates.to_json())

# convert the object into a dict
objects_states_dict = objects_states_instance.to_dict()
# create an instance of ObjectsStates from a dict
objects_states_from_dict = ObjectsStates.from_dict(objects_states_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


