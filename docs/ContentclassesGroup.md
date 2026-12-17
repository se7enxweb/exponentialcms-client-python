# ContentclassesGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**class_count** | **int** |  | 
**created** | **datetime** |  | 
**modified** | **datetime** |  | 

## Example

```python
from exponentialcms_client.models.contentclasses_group import ContentclassesGroup

# TODO update the JSON string below
json = "{}"
# create an instance of ContentclassesGroup from a JSON string
contentclasses_group_instance = ContentclassesGroup.from_json(json)
# print the JSON string representation of the object
print(ContentclassesGroup.to_json())

# convert the object into a dict
contentclasses_group_dict = contentclasses_group_instance.to_dict()
# create an instance of ContentclassesGroup from a dict
contentclasses_group_from_dict = ContentclassesGroup.from_dict(contentclasses_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


