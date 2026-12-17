# WorkflowsStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** |  | 
**code** | **int** |  | 
**name** | **str** |  | 
**label** | **str** |  | 

## Example

```python
from exponentialcms_client.models.workflows_status import WorkflowsStatus

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsStatus from a JSON string
workflows_status_instance = WorkflowsStatus.from_json(json)
# print the JSON string representation of the object
print(WorkflowsStatus.to_json())

# convert the object into a dict
workflows_status_dict = workflows_status_instance.to_dict()
# create an instance of WorkflowsStatus from a dict
workflows_status_from_dict = WorkflowsStatus.from_dict(workflows_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


