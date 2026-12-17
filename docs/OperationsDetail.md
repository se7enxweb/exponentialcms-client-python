# OperationsDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operation** | [**OperationsOperation**](OperationsOperation.md) |  | 
**input_schema** | **str** | The JSON Schema of the input, as JSON. | 
**output_schema** | **str** | The JSON Schema of the answer, as JSON. | 

## Example

```python
from exponentialcms_client.models.operations_detail import OperationsDetail

# TODO update the JSON string below
json = "{}"
# create an instance of OperationsDetail from a JSON string
operations_detail_instance = OperationsDetail.from_json(json)
# print the JSON string representation of the object
print(OperationsDetail.to_json())

# convert the object into a dict
operations_detail_dict = operations_detail_instance.to_dict()
# create an instance of OperationsDetail from a dict
operations_detail_from_dict = OperationsDetail.from_dict(operations_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


