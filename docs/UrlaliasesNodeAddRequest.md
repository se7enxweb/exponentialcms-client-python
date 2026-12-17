# UrlaliasesNodeAddRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**alias** | **str** |  | 
**language** | **str** | A locale, e.g. eng-US. | 
**at_root** | **bool** | Place the alias at the top instead of below the node&#39;s parent. | [optional] [default to False]
**redirects** | **bool** |  | [optional] [default to False]

## Example

```python
from exponentialcms_client.models.urlaliases_node_add_request import UrlaliasesNodeAddRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UrlaliasesNodeAddRequest from a JSON string
urlaliases_node_add_request_instance = UrlaliasesNodeAddRequest.from_json(json)
# print the JSON string representation of the object
print(UrlaliasesNodeAddRequest.to_json())

# convert the object into a dict
urlaliases_node_add_request_dict = urlaliases_node_add_request_instance.to_dict()
# create an instance of UrlaliasesNodeAddRequest from a dict
urlaliases_node_add_request_from_dict = UrlaliasesNodeAddRequest.from_dict(urlaliases_node_add_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


