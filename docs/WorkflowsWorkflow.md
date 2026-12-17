# WorkflowsWorkflow


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**enabled** | **bool** |  | 
**event_count** | **int** |  | 
**groups** | [**List[WorkflowsGroup]**](WorkflowsGroup.md) |  | 
**modified** | **datetime** |  | 

## Example

```python
from exponentialcms_client.models.workflows_workflow import WorkflowsWorkflow

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsWorkflow from a JSON string
workflows_workflow_instance = WorkflowsWorkflow.from_json(json)
# print the JSON string representation of the object
print(WorkflowsWorkflow.to_json())

# convert the object into a dict
workflows_workflow_dict = workflows_workflow_instance.to_dict()
# create an instance of WorkflowsWorkflow from a dict
workflows_workflow_from_dict = WorkflowsWorkflow.from_dict(workflows_workflow_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


