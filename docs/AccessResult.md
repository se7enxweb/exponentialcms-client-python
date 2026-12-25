# AccessResult

Whether the requester holds one module function.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**module** | **str** | The module asked for (content). | 
**function** | **str** | The function asked for (create). | 
**access** | **str** | yes: without limitations; limited: by sections, subtrees, classes or the like, which are not answered; no: not at all, also for a module or function that does not exist. | 

## Example

```python
from exponentialcms_client.models.access_result import AccessResult

# TODO update the JSON string below
json = "{}"
# create an instance of AccessResult from a JSON string
access_result_instance = AccessResult.from_json(json)
# print the JSON string representation of the object
print(AccessResult.to_json())

# convert the object into a dict
access_result_dict = access_result_instance.to_dict()
# create an instance of AccessResult from a dict
access_result_from_dict = AccessResult.from_dict(access_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


