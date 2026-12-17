# EditorialApprovalRejectRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comment** | **str** | A comment kept as a message of the item. | [optional] 

## Example

```python
from exponentialcms_client.models.editorial_approval_reject_request import EditorialApprovalRejectRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialApprovalRejectRequest from a JSON string
editorial_approval_reject_request_instance = EditorialApprovalRejectRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialApprovalRejectRequest.to_json())

# convert the object into a dict
editorial_approval_reject_request_dict = editorial_approval_reject_request_instance.to_dict()
# create an instance of EditorialApprovalRejectRequest from a dict
editorial_approval_reject_request_from_dict = EditorialApprovalRejectRequest.from_dict(editorial_approval_reject_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


