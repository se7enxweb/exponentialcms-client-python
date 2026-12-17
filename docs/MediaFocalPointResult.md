# MediaFocalPointResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content_id** | **int** |  | 
**attribute** | **str** |  | 
**version** | **int** |  | 
**focal_point** | [**MediaFocalPoint**](MediaFocalPoint.md) |  | 
**crop** | [**MediaCrop**](MediaCrop.md) |  | 

## Example

```python
from exponentialcms_client.models.media_focal_point_result import MediaFocalPointResult

# TODO update the JSON string below
json = "{}"
# create an instance of MediaFocalPointResult from a JSON string
media_focal_point_result_instance = MediaFocalPointResult.from_json(json)
# print the JSON string representation of the object
print(MediaFocalPointResult.to_json())

# convert the object into a dict
media_focal_point_result_dict = media_focal_point_result_instance.to_dict()
# create an instance of MediaFocalPointResult from a dict
media_focal_point_result_from_dict = MediaFocalPointResult.from_dict(media_focal_point_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


