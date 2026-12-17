# MediaImage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content_id** | **int** |  | 
**attribute** | **str** |  | 
**alternative_text** | **str** |  | 
**original** | [**MediaVariation**](MediaVariation.md) |  | 
**variations** | [**List[MediaVariation]**](MediaVariation.md) |  | 
**srcset** | **str** | The variations as an HTML srcset with width descriptors, narrowest first. | 
**focal_point** | [**MediaFocalPoint**](MediaFocalPoint.md) |  | 
**crop** | [**MediaCrop**](MediaCrop.md) |  | 
**formats** | **List[str]** | Formats negotiated on these addresses (Accept). | 

## Example

```python
from exponentialcms_client.models.media_image import MediaImage

# TODO update the JSON string below
json = "{}"
# create an instance of MediaImage from a JSON string
media_image_instance = MediaImage.from_json(json)
# print the JSON string representation of the object
print(MediaImage.to_json())

# convert the object into a dict
media_image_dict = media_image_instance.to_dict()
# create an instance of MediaImage from a dict
media_image_from_dict = MediaImage.from_dict(media_image_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


