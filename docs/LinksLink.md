# LinksLink


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**url** | **str** |  | 
**valid** | **bool** | false: the link check (or an editor) found it broken. | 
**last_checked** | **str** | ISO 8601; null: never checked. | 
**modified** | **str** | ISO 8601: the last change of the address or its state. | 

## Example

```python
from exponentialcms_client.models.links_link import LinksLink

# TODO update the JSON string below
json = "{}"
# create an instance of LinksLink from a JSON string
links_link_instance = LinksLink.from_json(json)
# print the JSON string representation of the object
print(LinksLink.to_json())

# convert the object into a dict
links_link_dict = links_link_instance.to_dict()
# create an instance of LinksLink from a dict
links_link_from_dict = LinksLink.from_dict(links_link_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


