# MediaUploadCommitRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** | The alternative text (image) or the file name shown (file). | [optional] 

## Example

```python
from exponentialcms_client.models.media_upload_commit_request import MediaUploadCommitRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MediaUploadCommitRequest from a JSON string
media_upload_commit_request_instance = MediaUploadCommitRequest.from_json(json)
# print the JSON string representation of the object
print(MediaUploadCommitRequest.to_json())

# convert the object into a dict
media_upload_commit_request_dict = media_upload_commit_request_instance.to_dict()
# create an instance of MediaUploadCommitRequest from a dict
media_upload_commit_request_from_dict = MediaUploadCommitRequest.from_dict(media_upload_commit_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


