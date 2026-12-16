# ContentClass


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | 
**name** | **str** |  | 
**description** | **str** |  | [optional] 
**var_schema** | **str** | Its component schema in this document. | 
**graphql_type** | **str** |  | 
**container** | **bool** |  | 
**fields** | [**List[ContentClassField]**](ContentClassField.md) |  | 
**items_href** | **str** |  | 

## Example

```python
from exponentialcms_client.models.content_class import ContentClass

# TODO update the JSON string below
json = "{}"
# create an instance of ContentClass from a JSON string
content_class_instance = ContentClass.from_json(json)
# print the JSON string representation of the object
print(ContentClass.to_json())

# convert the object into a dict
content_class_dict = content_class_instance.to_dict()
# create an instance of ContentClass from a dict
content_class_from_dict = ContentClass.from_dict(content_class_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


