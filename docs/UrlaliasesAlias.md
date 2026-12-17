# UrlaliasesAlias


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** | What urlaliases.node.remove takes. | 
**path** | **str** |  | 
**language** | **str** |  | 
**redirects** | **bool** | The alias redirects to the node&#39;s address instead of showing it. | 

## Example

```python
from exponentialcms_client.models.urlaliases_alias import UrlaliasesAlias

# TODO update the JSON string below
json = "{}"
# create an instance of UrlaliasesAlias from a JSON string
urlaliases_alias_instance = UrlaliasesAlias.from_json(json)
# print the JSON string representation of the object
print(UrlaliasesAlias.to_json())

# convert the object into a dict
urlaliases_alias_dict = urlaliases_alias_instance.to_dict()
# create an instance of UrlaliasesAlias from a dict
urlaliases_alias_from_dict = UrlaliasesAlias.from_dict(urlaliases_alias_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


