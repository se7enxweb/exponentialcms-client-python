# EditorialApprovalCommentRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** |  | 

## Example

```python
from exponentialcms_client.models.editorial_approval_comment_request import EditorialApprovalCommentRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialApprovalCommentRequest from a JSON string
editorial_approval_comment_request_instance = EditorialApprovalCommentRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialApprovalCommentRequest.to_json())

# convert the object into a dict
editorial_approval_comment_request_dict = editorial_approval_comment_request_instance.to_dict()
# create an instance of EditorialApprovalCommentRequest from a dict
editorial_approval_comment_request_from_dict = EditorialApprovalCommentRequest.from_dict(editorial_approval_comment_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


