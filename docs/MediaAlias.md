# MediaAlias


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**max_width** | **int** | From the geometry filter; null when the alias has none. | 
**max_height** | **int** |  | 
**filters** | **List[str]** |  | 

## Example

```python
from exponentialcms_client.models.media_alias import MediaAlias

# TODO update the JSON string below
json = "{}"
# create an instance of MediaAlias from a JSON string
media_alias_instance = MediaAlias.from_json(json)
# print the JSON string representation of the object
print(MediaAlias.to_json())

# convert the object into a dict
media_alias_dict = media_alias_instance.to_dict()
# create an instance of MediaAlias from a dict
media_alias_from_dict = MediaAlias.from_dict(media_alias_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


