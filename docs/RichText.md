# RichText

A rich text field (ezxmltext).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**html** | **str** | Rendered HTML, as the site shows it. | 
**text** | **str** | Plain text. | 
**xml** | **str** | The stored XML. | 
**links** | [**List[RichTextLink]**](RichTextLink.md) | Every link of the stored XML, in the order of the document, with the address the site links to (resolved with the reader&#39;s rights; at most 500 links are resolved, the others have href null). The same as RichText.links in GraphQL. | 
**custom_tags** | [**List[RichTextCustomTag]**](RichTextCustomTag.md) | The custom tags of the stored XML as data, in the order of the document. The same as RichText.customTags in GraphQL. | 

## Example

```python
from exponentialcms_client.models.rich_text import RichText

# TODO update the JSON string below
json = "{}"
# create an instance of RichText from a JSON string
rich_text_instance = RichText.from_json(json)
# print the JSON string representation of the object
print(RichText.to_json())

# convert the object into a dict
rich_text_dict = rich_text_instance.to_dict()
# create an instance of RichText from a dict
rich_text_from_dict = RichText.from_dict(rich_text_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


