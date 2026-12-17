# UrlaliasesNode


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**names** | [**List[UrlaliasesName]**](UrlaliasesName.md) |  | 
**total** | **int** | The number of custom aliases. | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**aliases** | [**List[UrlaliasesAlias]**](UrlaliasesAlias.md) |  | 

## Example

```python
from exponentialcms_client.models.urlaliases_node import UrlaliasesNode

# TODO update the JSON string below
json = "{}"
# create an instance of UrlaliasesNode from a JSON string
urlaliases_node_instance = UrlaliasesNode.from_json(json)
# print the JSON string representation of the object
print(UrlaliasesNode.to_json())

# convert the object into a dict
urlaliases_node_dict = urlaliases_node_instance.to_dict()
# create an instance of UrlaliasesNode from a dict
urlaliases_node_from_dict = UrlaliasesNode.from_dict(urlaliases_node_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


