# MediaUploadSigned


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**upload** | [**MediaUpload**](MediaUpload.md) |  | 
**url** | **str** | Send the file as the body of a PUT to this address, without a key, before upload.expires. | 
**method** | **str** |  | 
**headers** | **Dict[str, str]** | The headers to send with the file. | 
**max_bytes** | **int** | The most bytes the address takes. | 

## Example

```python
from exponentialcms_client.models.media_upload_signed import MediaUploadSigned

# TODO update the JSON string below
json = "{}"
# create an instance of MediaUploadSigned from a JSON string
media_upload_signed_instance = MediaUploadSigned.from_json(json)
# print the JSON string representation of the object
print(MediaUploadSigned.to_json())

# convert the object into a dict
media_upload_signed_dict = media_upload_signed_instance.to_dict()
# create an instance of MediaUploadSigned from a dict
media_upload_signed_from_dict = MediaUploadSigned.from_dict(media_upload_signed_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


