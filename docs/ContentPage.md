# ContentPage

A page of content of any class.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[Content]**](Content.md) |  | 
**total** | **int** |  | 
**limit** | **int** |  | 
**offset** | **int** |  | 
**next_cursor** | **str** | Pass as cursor for the next page; null on the last. | 
**links** | [**PageLinks**](PageLinks.md) |  | 

## Example

```python
from exponentialcms_client.models.content_page import ContentPage

# TODO update the JSON string below
json = "{}"
# create an instance of ContentPage from a JSON string
content_page_instance = ContentPage.from_json(json)
# print the JSON string representation of the object
print(ContentPage.to_json())

# convert the object into a dict
content_page_dict = content_page_instance.to_dict()
# create an instance of ContentPage from a dict
content_page_from_dict = ContentPage.from_dict(content_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


