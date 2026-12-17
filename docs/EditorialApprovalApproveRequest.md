# EditorialApprovalApproveRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comment** | **str** | A comment kept as a message of the item. | [optional] 

## Example

```python
from exponentialcms_client.models.editorial_approval_approve_request import EditorialApprovalApproveRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialApprovalApproveRequest from a JSON string
editorial_approval_approve_request_instance = EditorialApprovalApproveRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialApprovalApproveRequest.to_json())

# convert the object into a dict
editorial_approval_approve_request_dict = editorial_approval_approve_request_instance.to_dict()
# create an instance of EditorialApprovalApproveRequest from a dict
editorial_approval_approve_request_from_dict = EditorialApprovalApproveRequest.from_dict(editorial_approval_approve_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


