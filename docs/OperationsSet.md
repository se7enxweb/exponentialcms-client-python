# OperationsSet

A feature set of the contract.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**set** | **str** |  | 
**description** | **str** |  | 
**version** | **str** |  | 
**operations** | **int** | How many of its operations this request may call. | 

## Example

```python
from exponentialcms_client.models.operations_set import OperationsSet

# TODO update the JSON string below
json = "{}"
# create an instance of OperationsSet from a JSON string
operations_set_instance = OperationsSet.from_json(json)
# print the JSON string representation of the object
print(OperationsSet.to_json())

# convert the object into a dict
operations_set_dict = operations_set_instance.to_dict()
# create an instance of OperationsSet from a dict
operations_set_from_dict = OperationsSet.from_dict(operations_set_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


