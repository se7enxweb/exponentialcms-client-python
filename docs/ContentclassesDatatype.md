# ContentclassesDatatype


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | 
**name** | **str** |  | 
**translatable** | **bool** |  | 
**searchable** | **bool** | The datatype can be indexed by the search engine. | 
**information_collector** | **bool** |  | 
**in_use** | **int** | Attributes of defined classes that have the datatype. | 

## Example

```python
from exponentialcms_client.models.contentclasses_datatype import ContentclassesDatatype

# TODO update the JSON string below
json = "{}"
# create an instance of ContentclassesDatatype from a JSON string
contentclasses_datatype_instance = ContentclassesDatatype.from_json(json)
# print the JSON string representation of the object
print(ContentclassesDatatype.to_json())

# convert the object into a dict
contentclasses_datatype_dict = contentclasses_datatype_instance.to_dict()
# create an instance of ContentclassesDatatype from a dict
contentclasses_datatype_from_dict = ContentclassesDatatype.from_dict(contentclasses_datatype_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


