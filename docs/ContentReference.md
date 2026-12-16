# ContentReference

Content a relation field points to, when the user may read it: follow href for all of it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**remote_id** | **str** |  | 
**class_identifier** | **str** |  | 
**name** | **str** |  | 
**main_location_id** | **int** |  | 
**url** | **str** |  | 
**href** | **str** |  | 

## Example

```python
from exponentialcms_client.models.content_reference import ContentReference

# TODO update the JSON string below
json = "{}"
# create an instance of ContentReference from a JSON string
content_reference_instance = ContentReference.from_json(json)
# print the JSON string representation of the object
print(ContentReference.to_json())

# convert the object into a dict
content_reference_dict = content_reference_instance.to_dict()
# create an instance of ContentReference from a dict
content_reference_from_dict = ContentReference.from_dict(content_reference_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


