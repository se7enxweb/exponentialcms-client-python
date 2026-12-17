# ContentclassesClass


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**identifier** | **str** |  | 
**remote_id** | **str** |  | 
**name** | **str** |  | 
**names** | **Dict[str, str]** | Language code &#x3D;&gt; text; only the languages that have one. | 
**description** | **str** |  | 
**descriptions** | **Dict[str, str]** | Language code &#x3D;&gt; text; only the languages that have one. | 
**groups** | [**List[ContentclassesGroupRef]**](ContentclassesGroupRef.md) |  | 
**container** | **bool** |  | 
**always_available** | **bool** |  | 
**initial_language** | **str** |  | 
**object_name_pattern** | **str** | As stored, e.g. &lt;short_title|title&gt;. | 
**url_alias_pattern** | **str** | As stored; empty: the object name pattern. | 
**sort_field** | **str** | The default sort of the children of a new node; null: a number this installation does not know. | 
**sort_order** | **str** |  | 
**object_count** | **int** |  | 
**in_api** | **bool** |  | 
**creator_id** | **int** |  | 
**modifier_id** | **int** |  | 
**created** | **datetime** |  | 
**modified** | **datetime** |  | 
**draft** | [**ContentclassesDraft**](ContentclassesDraft.md) |  | 
**attributes** | [**List[ContentclassesAttribute]**](ContentclassesAttribute.md) |  | 

## Example

```python
from exponentialcms_client.models.contentclasses_class import ContentclassesClass

# TODO update the JSON string below
json = "{}"
# create an instance of ContentclassesClass from a JSON string
contentclasses_class_instance = ContentclassesClass.from_json(json)
# print the JSON string representation of the object
print(ContentclassesClass.to_json())

# convert the object into a dict
contentclasses_class_dict = contentclasses_class_instance.to_dict()
# create an instance of ContentclassesClass from a dict
contentclasses_class_from_dict = ContentclassesClass.from_dict(contentclasses_class_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


