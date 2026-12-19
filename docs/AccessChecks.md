# AccessChecks

The answer of access.check: one item per module/function pair asked for, in the order asked, each pair once.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[AccessResult]**](AccessResult.md) | One per distinct pair of functions, in its order. | 

## Example

```python
from exponentialcms_client.models.access_checks import AccessChecks

# TODO update the JSON string below
json = "{}"
# create an instance of AccessChecks from a JSON string
access_checks_instance = AccessChecks.from_json(json)
# print the JSON string representation of the object
print(AccessChecks.to_json())

# convert the object into a dict
access_checks_dict = access_checks_instance.to_dict()
# create an instance of AccessChecks from a dict
access_checks_from_dict = AccessChecks.from_dict(access_checks_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


