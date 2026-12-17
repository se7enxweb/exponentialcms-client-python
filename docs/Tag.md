# Tag

A tag of eztags: a keyword in a tree of keywords (the keyword in the translation of the field).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**keyword** | **str** |  | 
**remote_id** | **str** |  | 
**parent_id** | **int** | 0 for a top tag. | 
**main_tag_id** | **int** | The tag this one is a synonym of (0: none). | 
**depth** | **int** |  | 
**path_string** | **str** |  | 
**languages** | **List[str]** |  | 

## Example

```python
from exponentialcms_client.models.tag import Tag

# TODO update the JSON string below
json = "{}"
# create an instance of Tag from a JSON string
tag_instance = Tag.from_json(json)
# print the JSON string representation of the object
print(Tag.to_json())

# convert the object into a dict
tag_dict = tag_instance.to_dict()
# create an instance of Tag from a dict
tag_from_dict = Tag.from_dict(tag_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


