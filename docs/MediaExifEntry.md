# MediaExifEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | **str** |  | 
**value** | **str** |  | 

## Example

```python
from exponentialcms_client.models.media_exif_entry import MediaExifEntry

# TODO update the JSON string below
json = "{}"
# create an instance of MediaExifEntry from a JSON string
media_exif_entry_instance = MediaExifEntry.from_json(json)
# print the JSON string representation of the object
print(MediaExifEntry.to_json())

# convert the object into a dict
media_exif_entry_dict = media_exif_entry_instance.to_dict()
# create an instance of MediaExifEntry from a dict
media_exif_entry_from_dict = MediaExifEntry.from_dict(media_exif_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


