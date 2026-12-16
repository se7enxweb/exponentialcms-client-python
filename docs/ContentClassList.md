# ContentClassList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[ContentClass]**](ContentClass.md) |  | 
**schema_hash** | **str** |  | 

## Example

```python
from exponentialcms_client.models.content_class_list import ContentClassList

# TODO update the JSON string below
json = "{}"
# create an instance of ContentClassList from a JSON string
content_class_list_instance = ContentClassList.from_json(json)
# print the JSON string representation of the object
print(ContentClassList.to_json())

# convert the object into a dict
content_class_list_dict = content_class_list_instance.to_dict()
# create an instance of ContentClassList from a dict
content_class_list_from_dict = ContentClassList.from_dict(content_class_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


