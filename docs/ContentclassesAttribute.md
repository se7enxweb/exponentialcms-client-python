# ContentclassesAttribute


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**identifier** | **str** |  | 
**datatype** | **str** |  | 
**name** | **str** |  | 
**names** | **Dict[str, str]** | Language code &#x3D;&gt; text; only the languages that have one. | 
**description** | **str** |  | 
**descriptions** | **Dict[str, str]** | Language code &#x3D;&gt; text; only the languages that have one. | 
**placement** | **int** | The order in the edit form. | 
**category** | **str** | The edit form tab (content.ini [ClassAttributeSettings]); null: the default. | 
**required** | **bool** |  | 
**searchable** | **bool** |  | 
**translatable** | **bool** |  | 
**information_collector** | **bool** |  | 
**in_api** | **bool** | The content API serves the field (not in HiddenFieldList[] or HiddenDatatypeList[], the class in the API). | 

## Example

```python
from exponentialcms_client.models.contentclasses_attribute import ContentclassesAttribute

# TODO update the JSON string below
json = "{}"
# create an instance of ContentclassesAttribute from a JSON string
contentclasses_attribute_instance = ContentclassesAttribute.from_json(json)
# print the JSON string representation of the object
print(ContentclassesAttribute.to_json())

# convert the object into a dict
contentclasses_attribute_dict = contentclasses_attribute_instance.to_dict()
# create an instance of ContentclassesAttribute from a dict
contentclasses_attribute_from_dict = ContentclassesAttribute.from_dict(contentclasses_attribute_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


