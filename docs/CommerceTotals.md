# CommerceTotals


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**lines** | **int** |  | 
**quantity** | **int** |  | 
**total_inc_vat** | **float** | Lines and shipping. | 
**total_ex_vat** | **float** |  | 
**vat** | **float** |  | 
**shipping_inc_vat** | **float** | By the shipping handler (shop.ini); null: none. | 
**shipping_ex_vat** | **float** |  | 

## Example

```python
from exponentialcms_client.models.commerce_totals import CommerceTotals

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceTotals from a JSON string
commerce_totals_instance = CommerceTotals.from_json(json)
# print the JSON string representation of the object
print(CommerceTotals.to_json())

# convert the object into a dict
commerce_totals_dict = commerce_totals_instance.to_dict()
# create an instance of CommerceTotals from a dict
commerce_totals_from_dict = CommerceTotals.from_dict(commerce_totals_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


