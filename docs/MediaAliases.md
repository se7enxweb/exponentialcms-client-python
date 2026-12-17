# MediaAliases


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**generation** | **str** |  | 
**negotiate** | **bool** | WebP/AVIF are answered on the same address by Accept. | 
**formats** | **List[str]** | The formats the server can write here. | 
**aliases** | [**List[MediaAlias]**](MediaAlias.md) |  | 

## Example

```python
from exponentialcms_client.models.media_aliases import MediaAliases

# TODO update the JSON string below
json = "{}"
# create an instance of MediaAliases from a JSON string
media_aliases_instance = MediaAliases.from_json(json)
# print the JSON string representation of the object
print(MediaAliases.to_json())

# convert the object into a dict
media_aliases_dict = media_aliases_instance.to_dict()
# create an instance of MediaAliases from a dict
media_aliases_from_dict = MediaAliases.from_dict(media_aliases_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


