# ViewTemplate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source** | **str** |  | 
**file** | **str** | From the installation root; null when no design has the template. | 
**design** | **str** |  | 
**overridden** | **bool** |  | 

## Example

```python
from exponentialcms_client.models.view_template import ViewTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of ViewTemplate from a JSON string
view_template_instance = ViewTemplate.from_json(json)
# print the JSON string representation of the object
print(ViewTemplate.to_json())

# convert the object into a dict
view_template_dict = view_template_instance.to_dict()
# create an instance of ViewTemplate from a dict
view_template_from_dict = ViewTemplate.from_dict(view_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


