# ContentBase

What every content has; the fields depend on its class.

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
from exponentialcms_client.models.content_base import ContentBase

# TODO update the JSON string below
json = "{}"
# create an instance of ContentBase from a JSON string
content_base_instance = ContentBase.from_json(json)
# print the JSON string representation of the object
print(ContentBase.to_json())

# convert the object into a dict
content_base_dict = content_base_instance.to_dict()
# create an instance of ContentBase from a dict
content_base_from_dict = ContentBase.from_dict(content_base_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


