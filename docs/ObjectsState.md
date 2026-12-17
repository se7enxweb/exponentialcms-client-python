# ObjectsState


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group** | **str** |  | 
**state** | **str** |  | 
**name** | **str** |  | 

## Example

```python
from exponentialcms_client.models.objects_state import ObjectsState

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsState from a JSON string
objects_state_instance = ObjectsState.from_json(json)
# print the JSON string representation of the object
print(ObjectsState.to_json())

# convert the object into a dict
objects_state_dict = objects_state_instance.to_dict()
# create an instance of ObjectsState from a dict
objects_state_from_dict = ObjectsState.from_dict(objects_state_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


