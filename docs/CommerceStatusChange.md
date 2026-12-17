# CommerceStatusChange


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | 
**modified** | **str** |  | 

## Example

```python
from exponentialcms_client.models.commerce_status_change import CommerceStatusChange

# TODO update the JSON string below
json = "{}"
# create an instance of CommerceStatusChange from a JSON string
commerce_status_change_instance = CommerceStatusChange.from_json(json)
# print the JSON string representation of the object
print(CommerceStatusChange.to_json())

# convert the object into a dict
commerce_status_change_dict = commerce_status_change_instance.to_dict()
# create an instance of CommerceStatusChange from a dict
commerce_status_change_from_dict = CommerceStatusChange.from_dict(commerce_status_change_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


