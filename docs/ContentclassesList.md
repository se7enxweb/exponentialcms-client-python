# ContentclassesList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | 
**items** | [**List[ContentclassesSummary]**](ContentclassesSummary.md) |  | 

## Example

```python
from exponentialcms_client.models.contentclasses_list import ContentclassesList

# TODO update the JSON string below
json = "{}"
# create an instance of ContentclassesList from a JSON string
contentclasses_list_instance = ContentclassesList.from_json(json)
# print the JSON string representation of the object
print(ContentclassesList.to_json())

# convert the object into a dict
contentclasses_list_dict = contentclasses_list_instance.to_dict()
# create an instance of ContentclassesList from a dict
contentclasses_list_from_dict = ContentclassesList.from_dict(contentclasses_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


