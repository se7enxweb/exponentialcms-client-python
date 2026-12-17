# CommerceAccount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**first_name** | **str** |  | 
**last_name** | **str** |  | 
**email** | **str** |  | 
**street1** | **str** |  | 
**street2** | **str** |  | 
**zip** | **str** |  | 
**city** | **str** |  | 
**state** | **str** |  | 
**country** | **str** |  | 
**phone** | **str** |  | 
**comment** | **str** |  | 

## Example

```python
from exponentialcms_client.models.commerce_account import CommerceAccount

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceAccount from a JSON string
commerce_account_instance = CommerceAccount.from_json(json)
# print the JSON string representation of the object
print(CommerceAccount.to_json())

# convert the object into a dict
commerce_account_dict = commerce_account_instance.to_dict()
# create an instance of CommerceAccount from a dict
commerce_account_from_dict = CommerceAccount.from_dict(commerce_account_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


