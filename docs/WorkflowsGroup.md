# WorkflowsGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 

## Example

```python
from exponentialcms_client.models.workflows_group import WorkflowsGroup

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsGroup from a JSON string
workflows_group_instance = WorkflowsGroup.from_json(json)
# print the JSON string representation of the object
print(WorkflowsGroup.to_json())

# convert the object into a dict
workflows_group_dict = workflows_group_instance.to_dict()
# create an instance of WorkflowsGroup from a dict
workflows_group_from_dict = WorkflowsGroup.from_dict(workflows_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


