# ViewOverride


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**block** | **str** | The block of override.ini (full_frontpage). | 
**source** | **str** | The template it overrides (node/view/full.tpl). | 
**match_file** | **str** | MatchFile of the block, below override/templates (full/frontpage.tpl). | 
**file** | **str** | The file found, from the installation root; null when no design has it. | 
**design** | **str** | The design the file was found in (media, standard). | 
**conditions** | **Dict[str, str]** | The Match[] conditions of the block ({\&quot;class_identifier\&quot;:\&quot;frontpage\&quot;}). | 

## Example

```python
from exponentialcms_client.models.view_override import ViewOverride

# TODO update the JSON string below
json = "{}"
# create an instance of ViewOverride from a JSON string
view_override_instance = ViewOverride.from_json(json)
# print the JSON string representation of the object
print(ViewOverride.to_json())

# convert the object into a dict
view_override_dict = view_override_instance.to_dict()
# create an instance of ViewOverride from a dict
view_override_from_dict = ViewOverride.from_dict(view_override_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


