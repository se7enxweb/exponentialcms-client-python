# WorkflowsEvent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**position** | **int** |  | 
**type** | **str** | The event type, e.g. event_ezapprove. | 
**type_name** | **str** |  | 
**description** | **str** |  | 

## Example

```python
from exponentialcms_client.models.workflows_event import WorkflowsEvent

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsEvent from a JSON string
workflows_event_instance = WorkflowsEvent.from_json(json)
# print the JSON string representation of the object
print(WorkflowsEvent.to_json())

# convert the object into a dict
workflows_event_dict = workflows_event_instance.to_dict()
# create an instance of WorkflowsEvent from a dict
workflows_event_from_dict = WorkflowsEvent.from_dict(workflows_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


