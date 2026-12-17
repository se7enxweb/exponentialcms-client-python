# WorkflowsStep


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**position** | **int** |  | 
**type** | **str** |  | 
**type_name** | **str** |  | 
**description** | **str** |  | 
**status** | **str** | The event status name, empty when unknown. | 

## Example

```python
from exponentialcms_client.models.workflows_step import WorkflowsStep

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsStep from a JSON string
workflows_step_instance = WorkflowsStep.from_json(json)
# print the JSON string representation of the object
print(WorkflowsStep.to_json())

# convert the object into a dict
workflows_step_dict = workflows_step_instance.to_dict()
# create an instance of WorkflowsStep from a dict
workflows_step_from_dict = WorkflowsStep.from_dict(workflows_step_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


