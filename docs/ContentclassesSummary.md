# ContentclassesSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**identifier** | **str** |  | 
**remote_id** | **str** |  | 
**name** | **str** |  | 
**groups** | [**List[ContentclassesGroupRef]**](ContentclassesGroupRef.md) |  | 
**container** | **bool** |  | 
**always_available** | **bool** |  | 
**attribute_count** | **int** |  | 
**object_count** | **int** | Published objects of the class. | 
**in_api** | **bool** | The content API (/api/content/v1/classes, GraphQL) serves the class. | 
**modified** | **datetime** |  | 

## Example

```python
from exponentialcms_client.models.contentclasses_summary import ContentclassesSummary

# TODO update the JSON string below
json = "{}"
# create an instance of ContentclassesSummary from a JSON string
contentclasses_summary_instance = ContentclassesSummary.from_json(json)
# print the JSON string representation of the object
print(ContentclassesSummary.to_json())

# convert the object into a dict
contentclasses_summary_dict = contentclasses_summary_instance.to_dict()
# create an instance of ContentclassesSummary from a dict
contentclasses_summary_from_dict = ContentclassesSummary.from_dict(contentclasses_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


