# MediaUpload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**upload_id** | **str** |  | 
**state** | **str** |  | 
**content_id** | **int** |  | 
**version** | **int** |  | 
**attribute** | **str** |  | 
**language** | **str** |  | 
**name** | **str** | The file name, without a path. | 
**type** | **str** | The MIME type the client named. | 
**size** | **int** | The most bytes the upload was signed for. | 
**bytes** | **int** | The bytes received; null before. | 
**sha256** | **str** |  | 
**reason** | **str** | Why the file was refused (UploadCheckList[], MaxUploadSize). | 
**expires** | **str** |  | 

## Example

```python
from exponentialcms_client.models.media_upload import MediaUpload

# TODO update the JSON string below
json = "{}"
# create an instance of MediaUpload from a JSON string
media_upload_instance = MediaUpload.from_json(json)
# print the JSON string representation of the object
print(MediaUpload.to_json())

# convert the object into a dict
media_upload_dict = media_upload_instance.to_dict()
# create an instance of MediaUpload from a dict
media_upload_from_dict = MediaUpload.from_dict(media_upload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


