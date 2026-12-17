# MediaFocalPointSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **int** | A draft (editorialDraftsCreate); publishing it publishes the focal point. | 
**language** | **str** | Default: the draft&#39;s initial language. | [optional] 
**focal_point** | [**MediaFocalPoint**](MediaFocalPoint.md) |  | 
**crop** | [**MediaCrop**](MediaCrop.md) |  | [optional] 

## Example

```python
from exponentialcms_client.models.media_focal_point_set_request import MediaFocalPointSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MediaFocalPointSetRequest from a JSON string
media_focal_point_set_request_instance = MediaFocalPointSetRequest.from_json(json)
# print the JSON string representation of the object
print(MediaFocalPointSetRequest.to_json())

# convert the object into a dict
media_focal_point_set_request_dict = media_focal_point_set_request_instance.to_dict()
# create an instance of MediaFocalPointSetRequest from a dict
media_focal_point_set_request_from_dict = MediaFocalPointSetRequest.from_dict(media_focal_point_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


