# WorkflowsProcess


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**status** | [**WorkflowsStatus**](WorkflowsStatus.md) |  | 
**content_id** | **int** |  | 
**version** | **int** |  | 
**content_name** | **str** | null: the content is gone or the requester may not read it. | 
**content_exists** | **bool** |  | 
**user_id** | **int** |  | 
**user_name** | **str** |  | 
**workflow_id** | **int** |  | 
**workflow_name** | **str** |  | 
**step** | [**WorkflowsStep**](WorkflowsStep.md) |  | 
**created** | **datetime** |  | 
**modified** | **datetime** |  | 
**stuck** | **bool** | Not ended and idle for more than a day. | 
**approval_item_id** | **int** | The collaboration item of an approval it waits in. | 
**waiting_for** | **str** |  | 

## Example

```python
from exponentialcms_client.models.workflows_process import WorkflowsProcess

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsProcess from a JSON string
workflows_process_instance = WorkflowsProcess.from_json(json)
# print the JSON string representation of the object
print(WorkflowsProcess.to_json())

# convert the object into a dict
workflows_process_dict = workflows_process_instance.to_dict()
# create an instance of WorkflowsProcess from a dict
workflows_process_from_dict = WorkflowsProcess.from_dict(workflows_process_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


