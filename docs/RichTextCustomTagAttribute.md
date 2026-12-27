# RichTextCustomTagAttribute

An attribute of a custom tag.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**type** | **str** |  | 
**value** | **str** | The value (true/false, an ISO date, a number as text); the default for an invalid stored value. | 

## Example

```python
from exponentialcms_client.models.rich_text_custom_tag_attribute import RichTextCustomTagAttribute

# TODO update the JSON string below
json = "{}"
# create an instance of RichTextCustomTagAttribute from a JSON string
rich_text_custom_tag_attribute_instance = RichTextCustomTagAttribute.from_json(json)
# print the JSON string representation of the object
print(RichTextCustomTagAttribute.to_json())

# convert the object into a dict
rich_text_custom_tag_attribute_dict = rich_text_custom_tag_attribute_instance.to_dict()
# create an instance of RichTextCustomTagAttribute from a dict
rich_text_custom_tag_attribute_from_dict = RichTextCustomTagAttribute.from_dict(rich_text_custom_tag_attribute_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


