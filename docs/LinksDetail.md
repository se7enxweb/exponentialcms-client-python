# LinksDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**url** | **str** |  | 
**valid** | **bool** | false: the link check (or an editor) found it broken. | 
**last_checked** | **str** | ISO 8601; null: never checked. | 
**modified** | **str** | ISO 8601: the last change of the address or its state. | 
**usages** | [**List[LinksUsage]**](LinksUsage.md) | Published versions that link to it, of content the requester may read. | 
**hidden_usages** | **int** | Uses in content the requester may not read. | 

## Example

```python
from exponentialcms_client.models.links_detail import LinksDetail

# TODO update the JSON string below
json = "{}"
# create an instance of LinksDetail from a JSON string
links_detail_instance = LinksDetail.from_json(json)
# print the JSON string representation of the object
print(LinksDetail.to_json())

# convert the object into a dict
links_detail_dict = links_detail_instance.to_dict()
# create an instance of LinksDetail from a dict
links_detail_from_dict = LinksDetail.from_dict(links_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


