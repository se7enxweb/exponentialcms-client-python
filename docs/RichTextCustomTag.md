# RichTextCustomTag

A custom tag of a rich text field (a <custom> of the stored XML): typed attributes for a library tag.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name as stored (an alias for an old tag id). | 
**tag** | **str** | The tag the name stands for; null for a tag the site does not define. | 
**library** | **bool** |  | 
**inline** | **bool** |  | 
**attributes** | [**List[RichTextCustomTagAttribute]**](RichTextCustomTagAttribute.md) |  | 
**errors** | **List[str]** |  | 
**text** | **str** |  | 
**children** | [**List[RichTextCustomTag]**](RichTextCustomTag.md) |  | 

## Example

```python
from exponentialcms_client.models.rich_text_custom_tag import RichTextCustomTag

# TODO update the JSON string below
json = "{}"
# create an instance of RichTextCustomTag from a JSON string
rich_text_custom_tag_instance = RichTextCustomTag.from_json(json)
# print the JSON string representation of the object
print(RichTextCustomTag.to_json())

# convert the object into a dict
rich_text_custom_tag_dict = rich_text_custom_tag_instance.to_dict()
# create an instance of RichTextCustomTag from a dict
rich_text_custom_tag_from_dict = RichTextCustomTag.from_dict(rich_text_custom_tag_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


