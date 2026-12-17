# MediaUploadSignRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content_id** | **int** |  | 
**version** | **int** | A draft of the requester (editorialDraftsCreate). | 
**attribute** | **str** | An image, file or media field. | 
**language** | **str** | Default: the draft&#39;s initial language. | [optional] 
**name** | **str** | The file name (no path is kept). | 
**type** | **str** |  | [optional] 
**size** | **int** | The size of the file in bytes: the address takes no more. | 

## Example

```python
from exponentialcms_client.models.media_upload_sign_request import MediaUploadSignRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MediaUploadSignRequest from a JSON string
media_upload_sign_request_instance = MediaUploadSignRequest.from_json(json)
# print the JSON string representation of the object
print(MediaUploadSignRequest.to_json())

# convert the object into a dict
media_upload_sign_request_dict = media_upload_sign_request_instance.to_dict()
# create an instance of MediaUploadSignRequest from a dict
media_upload_sign_request_from_dict = MediaUploadSignRequest.from_dict(media_upload_sign_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


