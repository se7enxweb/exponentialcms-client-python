# MediaCrop


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**x** | **float** |  | 
**y** | **float** |  | 
**width** | **float** |  | 
**height** | **float** |  | 

## Example

```python
from exponentialcms_client.models.media_crop import MediaCrop

# TODO update the JSON string below
json = "{}"
# create an instance of MediaCrop from a JSON string
media_crop_instance = MediaCrop.from_json(json)
# print the JSON string representation of the object
print(MediaCrop.to_json())

# convert the object into a dict
media_crop_dict = media_crop_instance.to_dict()
# create an instance of MediaCrop from a dict
media_crop_from_dict = MediaCrop.from_dict(media_crop_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


