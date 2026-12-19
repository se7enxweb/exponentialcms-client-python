# OperationProblem

A problem answered by an operation of a feature set (RFC 9457); code is one of the codes the operation names.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**title** | **str** |  | 
**status** | **int** |  | 
**detail** | **str** |  | [optional] 
**code** | **str** |  | 
**request_id** | **str** |  | [optional] 
**errors** | [**List[OperationProblemErrorsInner]**](OperationProblemErrorsInner.md) | With code invalid (and some others): what failed, as sentences or as field and message. | [optional] 
**current_version** | **int** | With code conflict of a publish with expectedVersion: the version published now. | [optional] 

## Example

```python
from exponentialcms_client.models.operation_problem import OperationProblem

# TODO update the JSON string below
json = "{}"
# create an instance of OperationProblem from a JSON string
operation_problem_instance = OperationProblem.from_json(json)
# print the JSON string representation of the object
print(OperationProblem.to_json())

# convert the object into a dict
operation_problem_dict = operation_problem_instance.to_dict()
# create an instance of OperationProblem from a dict
operation_problem_from_dict = OperationProblem.from_dict(operation_problem_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


