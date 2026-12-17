# WorkflowsCancelled


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**cancelled** | **bool** |  | 
**version_to_draft** | **bool** | The pending version is a draft again. | 
**approval_closed** | **int** | The collaboration item taken out of the inbox. | 
**message** | **str** |  | 

## Example

```python
from exponentialcms_client.models.workflows_cancelled import WorkflowsCancelled

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsCancelled from a JSON string
workflows_cancelled_instance = WorkflowsCancelled.from_json(json)
# print the JSON string representation of the object
print(WorkflowsCancelled.to_json())

# convert the object into a dict
workflows_cancelled_dict = workflows_cancelled_instance.to_dict()
# create an instance of WorkflowsCancelled from a dict
workflows_cancelled_from_dict = WorkflowsCancelled.from_dict(workflows_cancelled_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


