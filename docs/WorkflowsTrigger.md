# WorkflowsTrigger


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**module** | **str** |  | 
**function** | **str** |  | 
**connect** | **str** |  | 
**name** | **str** |  | 
**label** | **str** |  | 
**workflow_id** | **int** |  | 
**workflow_name** | **str** | null: the workflow is gone. | 

## Example

```python
from exponentialcms_client.models.workflows_trigger import WorkflowsTrigger

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsTrigger from a JSON string
workflows_trigger_instance = WorkflowsTrigger.from_json(json)
# print the JSON string representation of the object
print(WorkflowsTrigger.to_json())

# convert the object into a dict
workflows_trigger_dict = workflows_trigger_instance.to_dict()
# create an instance of WorkflowsTrigger from a dict
workflows_trigger_from_dict = WorkflowsTrigger.from_dict(workflows_trigger_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


