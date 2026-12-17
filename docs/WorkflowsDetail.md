# WorkflowsDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**enabled** | **bool** |  | 
**event_count** | **int** |  | 
**groups** | [**List[WorkflowsGroup]**](WorkflowsGroup.md) |  | 
**modified** | **datetime** |  | 
**events** | [**List[WorkflowsEvent]**](WorkflowsEvent.md) |  | 
**triggers** | [**List[WorkflowsTrigger]**](WorkflowsTrigger.md) |  | 

## Example

```python
from exponentialcms_client.models.workflows_detail import WorkflowsDetail

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsDetail from a JSON string
workflows_detail_instance = WorkflowsDetail.from_json(json)
# print the JSON string representation of the object
print(WorkflowsDetail.to_json())

# convert the object into a dict
workflows_detail_dict = workflows_detail_instance.to_dict()
# create an instance of WorkflowsDetail from a dict
workflows_detail_from_dict = WorkflowsDetail.from_dict(workflows_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


