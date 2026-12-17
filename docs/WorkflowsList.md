# WorkflowsList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**groups** | [**List[WorkflowsGroup]**](WorkflowsGroup.md) |  | 
**items** | [**List[WorkflowsWorkflow]**](WorkflowsWorkflow.md) |  | 

## Example

```python
from exponentialcms_client.models.workflows_list import WorkflowsList

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsList from a JSON string
workflows_list_instance = WorkflowsList.from_json(json)
# print the JSON string representation of the object
print(WorkflowsList.to_json())

# convert the object into a dict
workflows_list_dict = workflows_list_instance.to_dict()
# create an instance of WorkflowsList from a dict
workflows_list_from_dict = WorkflowsList.from_dict(workflows_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


