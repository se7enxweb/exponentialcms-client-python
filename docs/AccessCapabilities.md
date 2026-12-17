# AccessCapabilities


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**signed_in** | **bool** |  | 
**nodes** | [**List[AccessNode]**](AccessNode.md) |  | 

## Example

```python
from exponentialcms_client.models.access_capabilities import AccessCapabilities

# TODO update the JSON string below
json = "{}"
# create an instance of AccessCapabilities from a JSON string
access_capabilities_instance = AccessCapabilities.from_json(json)
# print the JSON string representation of the object
print(AccessCapabilities.to_json())

# convert the object into a dict
access_capabilities_dict = access_capabilities_instance.to_dict()
# create an instance of AccessCapabilities from a dict
access_capabilities_from_dict = AccessCapabilities.from_dict(access_capabilities_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


