# AccessCapabilities

The answer of access.capabilities: one item per node asked for, in the order asked, each node once.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**signed_in** | **bool** | The request runs as a signed-in user (false: the anonymous user). | 
**nodes** | [**List[AccessNode]**](AccessNode.md) | One per distinct node id asked for, in the order of nodeIds. | 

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


