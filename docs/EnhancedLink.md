# EnhancedLink

An enhanced link field (ngenhancedlink): a link to content of the site or to an address outside it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | internal or external. | 
**url** | **str** | The address: of the content in this siteaccess, or the external one. | 
**label** | **str** |  | 
**target** | **str** |  | 
**suffix** | **str** |  | 
**rel** | **str** |  | 
**reference** | **str** | The reference as stored: the content id of an internal link (content imported from another installation may keep that installation&#39;s id), the address of an external one. | 
**content** | [**ContentReference**](ContentReference.md) |  | 

## Example

```python
from exponentialcms_client.models.enhanced_link import EnhancedLink

# TODO update the JSON string below
json = "{}"
# create an instance of EnhancedLink from a JSON string
enhanced_link_instance = EnhancedLink.from_json(json)
# print the JSON string representation of the object
print(EnhancedLink.to_json())

# convert the object into a dict
enhanced_link_dict = enhanced_link_instance.to_dict()
# create an instance of EnhancedLink from a dict
enhanced_link_from_dict = EnhancedLink.from_dict(enhanced_link_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


