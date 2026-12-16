# ImageVariation

An image in one alias of image.ini.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**alias** | **str** |  | 
**url** | **str** |  | 
**width** | **int** |  | 
**height** | **int** |  | 
**mime_type** | **str** |  | 

## Example

```python
from exponentialcms_client.models.image_variation import ImageVariation

# TODO update the JSON string below
json = "{}"
# create an instance of ImageVariation from a JSON string
image_variation_instance = ImageVariation.from_json(json)
# print the JSON string representation of the object
print(ImageVariation.to_json())

# convert the object into a dict
image_variation_dict = image_variation_instance.to_dict()
# create an instance of ImageVariation from a dict
image_variation_from_dict = ImageVariation.from_dict(image_variation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


