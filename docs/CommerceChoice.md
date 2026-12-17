# CommerceChoice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**value** | **str** |  | 
**additional_price** | **float** |  | 

## Example

```python
from exponentialcms_client.models.commerce_choice import CommerceChoice

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceChoice from a JSON string
commerce_choice_instance = CommerceChoice.from_json(json)
# print the JSON string representation of the object
print(CommerceChoice.to_json())

# convert the object into a dict
commerce_choice_dict = commerce_choice_instance.to_dict()
# create an instance of CommerceChoice from a dict
commerce_choice_from_dict = CommerceChoice.from_dict(commerce_choice_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


