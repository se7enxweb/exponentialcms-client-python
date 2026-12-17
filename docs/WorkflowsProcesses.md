# WorkflowsProcesses


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | 
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**summary** | [**WorkflowsSummary**](WorkflowsSummary.md) |  | 
**items** | [**List[WorkflowsProcess]**](WorkflowsProcess.md) |  | 

## Example

```python
from exponentialcms_client.models.workflows_processes import WorkflowsProcesses

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsProcesses from a JSON string
workflows_processes_instance = WorkflowsProcesses.from_json(json)
# print the JSON string representation of the object
print(WorkflowsProcesses.to_json())

# convert the object into a dict
workflows_processes_dict = workflows_processes_instance.to_dict()
# create an instance of WorkflowsProcesses from a dict
workflows_processes_from_dict = WorkflowsProcesses.from_dict(workflows_processes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


