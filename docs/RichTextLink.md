# RichTextLink

A link of a rich text field (a <link> of the stored XML) and the address the site itself links to.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url_id** | **int** | The url_id of the link: an entry of the table of external addresses. | 
**url** | **str** | The external address as stored, as data: http, https, mailto, tel or relative; null for any other scheme and for //host. Link with href. | 
**node_id** | **int** | The node the link names (node_id), or the node of the content the reader may read. | 
**object_id** | **int** | The content object the link names (object_id), or the one of the node the reader may read. | 
**node_remote_id** | **str** | The remote id of the node (as stored, or of the node the reader may read). | 
**object_remote_id** | **str** | The remote id of the content object (as stored, or of the content the reader may read). | 
**href** | **str** | The address the site links to; null when the reader may not read the content, it does not exist, or the address is unsafe. | 
**anchor** | **str** | The anchor of the link (anchor_name), already added to href after a #. | 

## Example

```python
from exponentialcms_client.models.rich_text_link import RichTextLink

# TODO update the JSON string below
json = "{}"
# create an instance of RichTextLink from a JSON string
rich_text_link_instance = RichTextLink.from_json(json)
# print the JSON string representation of the object
print(RichTextLink.to_json())

# convert the object into a dict
rich_text_link_dict = rich_text_link_instance.to_dict()
# create an instance of RichTextLink from a dict
rich_text_link_from_dict = RichTextLink.from_dict(rich_text_link_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


