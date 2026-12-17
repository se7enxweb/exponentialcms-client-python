# ObjectsStatesSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**states** | **List[str]** | group/state, as objects.states answers them. | 

## Example

```python
from exponentialcms_client.models.objects_states_set_request import ObjectsStatesSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsStatesSetRequest from a JSON string
objects_states_set_request_instance = ObjectsStatesSetRequest.from_json(json)
# print the JSON string representation of the object
print(ObjectsStatesSetRequest.to_json())

# convert the object into a dict
objects_states_set_request_dict = objects_states_set_request_instance.to_dict()
# create an instance of ObjectsStatesSetRequest from a dict
objects_states_set_request_from_dict = ObjectsStatesSetRequest.from_dict(objects_states_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


