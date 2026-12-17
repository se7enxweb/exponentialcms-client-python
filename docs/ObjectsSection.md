# ObjectsSection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**identifier** | **str** |  | 

## Example

```python
from exponentialcms_client.models.objects_section import ObjectsSection

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsSection from a JSON string
objects_section_instance = ObjectsSection.from_json(json)
# print the JSON string representation of the object
print(ObjectsSection.to_json())

# convert the object into a dict
objects_section_dict = objects_section_instance.to_dict()
# create an instance of ObjectsSection from a dict
objects_section_from_dict = ObjectsSection.from_dict(objects_section_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


