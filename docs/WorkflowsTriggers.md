# WorkflowsTriggers


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[WorkflowsTrigger]**](WorkflowsTrigger.md) |  | 

## Example

```python
from exponentialcms_client.models.workflows_triggers import WorkflowsTriggers

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowsTriggers from a JSON string
workflows_triggers_instance = WorkflowsTriggers.from_json(json)
# print the JSON string representation of the object
print(WorkflowsTriggers.to_json())

# convert the object into a dict
workflows_triggers_dict = workflows_triggers_instance.to_dict()
# create an instance of WorkflowsTriggers from a dict
workflows_triggers_from_dict = WorkflowsTriggers.from_dict(workflows_triggers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


