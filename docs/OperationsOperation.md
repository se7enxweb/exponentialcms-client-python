# OperationsOperation

An operation of the contract.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**set** | **str** |  | 
**kind** | **str** |  | 
**method** | **str** |  | 
**path** | **str** | Below /api/content/v1. | 
**graphql_field** | **str** | The root field of the GraphQL API: Query.&lt;name&gt; or Mutation.&lt;name&gt;. | 
**summary** | **str** |  | 
**scope** | **str** | The API key scope it needs. | 
**deprecated** | **str** | Why it is deprecated; null when it is not. | 
**events** | **List[str]** |  | 

## Example

```python
from exponentialcms_client.models.operations_operation import OperationsOperation

# TODO update the JSON string below
json = "{}"
# create an instance of OperationsOperation from a JSON string
operations_operation_instance = OperationsOperation.from_json(json)
# print the JSON string representation of the object
print(OperationsOperation.to_json())

# convert the object into a dict
operations_operation_dict = operations_operation_instance.to_dict()
# create an instance of OperationsOperation from a dict
operations_operation_from_dict = OperationsOperation.from_dict(operations_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


