# CommerceCheckoutStartRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**first_name** | **str** |  | 
**last_name** | **str** |  | 
**email** | **str** |  | 
**street1** | **str** |  | [optional] 
**street2** | **str** |  | [optional] 
**zip** | **str** |  | [optional] 
**city** | **str** |  | [optional] 
**state** | **str** |  | [optional] 
**country** | **str** |  | [optional] 
**phone** | **str** |  | [optional] 
**comment** | **str** |  | [optional] 

## Example

```python
from exponentialcms_client.models.commerce_checkout_start_request import CommerceCheckoutStartRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceCheckoutStartRequest from a JSON string
commerce_checkout_start_request_instance = CommerceCheckoutStartRequest.from_json(json)
# print the JSON string representation of the object
print(CommerceCheckoutStartRequest.to_json())

# convert the object into a dict
commerce_checkout_start_request_dict = commerce_checkout_start_request_instance.to_dict()
# create an instance of CommerceCheckoutStartRequest from a dict
commerce_checkout_start_request_from_dict = CommerceCheckoutStartRequest.from_dict(commerce_checkout_start_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


