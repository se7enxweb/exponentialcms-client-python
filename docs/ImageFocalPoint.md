# ImageFocalPoint

A focal point in whole percent from the left and from the top.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**x** | **int** |  | 
**y** | **int** |  | 

## Example

```python
from exponentialcms_client.models.image_focal_point import ImageFocalPoint

# TODO update the JSON string below
json = "{}"
# create an instance of ImageFocalPoint from a JSON string
image_focal_point_instance = ImageFocalPoint.from_json(json)
# print the JSON string representation of the object
print(ImageFocalPoint.to_json())

# convert the object into a dict
image_focal_point_dict = image_focal_point_instance.to_dict()
# create an instance of ImageFocalPoint from a dict
image_focal_point_from_dict = ImageFocalPoint.from_dict(image_focal_point_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


