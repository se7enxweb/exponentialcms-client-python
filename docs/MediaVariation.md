# MediaVariation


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
from exponentialcms_client.models.media_variation import MediaVariation

# TODO update the JSON string below
json = "{}"
# create an instance of MediaVariation from a JSON string
media_variation_instance = MediaVariation.from_json(json)
# print the JSON string representation of the object
print(MediaVariation.to_json())

# convert the object into a dict
media_variation_dict = media_variation_instance.to_dict()
# create an instance of MediaVariation from a dict
media_variation_from_dict = MediaVariation.from_dict(media_variation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


