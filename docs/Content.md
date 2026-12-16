# Content

Content of any class.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The content object id. | 
**remote_id** | **str** |  | 
**class_identifier** | **str** |  | 
**class_name** | **str** |  | 
**name** | **str** | The name, in the translation read. | 
**language** | **str** | The translation the fields are read in (eng-GB). | 
**languages** | **List[str]** |  | 
**main_language** | **str** |  | 
**published** | **datetime** |  | 
**modified** | **datetime** |  | 
**owner_id** | **int** |  | 
**section_id** | **int** |  | 
**main_location_id** | **int** |  | 
**url** | **str** | The address on the site, in this siteaccess. | 
**location** | [**Location**](Location.md) |  | 
**href** | **str** | This content in the API. | 
**fields** | **Dict[str, object]** |  | 

## Example

```python
from exponentialcms_client.models.content import Content

# TODO update the JSON string below
json = "{}"
# create an instance of Content from a JSON string
content_instance = Content.from_json(json)
# print the JSON string representation of the object
print(Content.to_json())

# convert the object into a dict
content_dict = content_instance.to_dict()
# create an instance of Content from a dict
content_from_dict = Content.from_dict(content_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


