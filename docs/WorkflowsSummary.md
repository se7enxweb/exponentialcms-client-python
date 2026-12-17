# WorkflowsSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | 
**waiting** | **int** |  | 
**cron** | **int** |  | 
**person** | **int** |  | 
**parent** | **int** |  | 
**stopped** | **int** |  | 
**failed** | **int** |  | 
**oldest_waiting** | **datetime** |  | 
**stuck** | **bool** | The oldest waiting process waits longer than a day. | 

## Example

```python
from exponentialcms_client.models.workflows_summary import WorkflowsSummary

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsSummary from a JSON string
workflows_summary_instance = WorkflowsSummary.from_json(json)
# print the JSON string representation of the object
print(WorkflowsSummary.to_json())

# convert the object into a dict
workflows_summary_dict = workflows_summary_instance.to_dict()
# create an instance of WorkflowsSummary from a dict
workflows_summary_from_dict = WorkflowsSummary.from_dict(workflows_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


