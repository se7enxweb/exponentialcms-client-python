# CommerceMoney


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency** | **str** |  | 
**inc_vat** | **float** |  | 
**ex_vat** | **float** |  | 

## Example

```python
from exponentialcms_client.models.commerce_money import CommerceMoney

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceMoney from a JSON string
commerce_money_instance = CommerceMoney.from_json(json)
# print the JSON string representation of the object
print(CommerceMoney.to_json())

# convert the object into a dict
commerce_money_dict = commerce_money_instance.to_dict()
# create an instance of CommerceMoney from a dict
commerce_money_from_dict = CommerceMoney.from_dict(commerce_money_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


