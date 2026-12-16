# ContentClassField


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | 
**name** | **str** |  | 
**description** | **str** |  | [optional] 
**datatype** | **str** |  | 
**required** | **bool** |  | 
**translatable** | **bool** |  | 
**searchable** | **bool** |  | 
**options** | [**List[SelectionOption]**](SelectionOption.md) |  | [optional] 

## Example

```python
from exponentialcms_client.models.content_class_field import ContentClassField

# TODO update the JSON string below
json = "{}"
# create an instance of ContentClassField from a JSON string
content_class_field_instance = ContentClassField.from_json(json)
# print the JSON string representation of the object
print(ContentClassField.to_json())

# convert the object into a dict
content_class_field_dict = content_class_field_instance.to_dict()
# create an instance of ContentClassField from a dict
content_class_field_from_dict = ContentClassField.from_dict(content_class_field_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


