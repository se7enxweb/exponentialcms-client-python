# CommerceLine


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**object_id** | **int** |  | 
**node_id** | **int** |  | 
**name** | **str** |  | 
**count** | **int** |  | 
**unit_inc_vat** | **float** |  | 
**unit_ex_vat** | **float** |  | 
**vat_percent** | **float** |  | 
**discount_percent** | **float** |  | 
**total_inc_vat** | **float** |  | 
**total_ex_vat** | **float** |  | 
**options** | [**List[CommerceLineOption]**](CommerceLineOption.md) |  | 

## Example

```python
from exponentialcms_client.models.commerce_line import CommerceLine

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceLine from a JSON string
commerce_line_instance = CommerceLine.from_json(json)
# print the JSON string representation of the object
print(CommerceLine.to_json())

# convert the object into a dict
commerce_line_dict = commerce_line_instance.to_dict()
# create an instance of CommerceLine from a dict
commerce_line_from_dict = CommerceLine.from_dict(commerce_line_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


