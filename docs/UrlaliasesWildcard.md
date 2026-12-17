# UrlaliasesWildcard


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**source** | **str** | * is any text. | 
**destination** | **str** | {n} is the text of the n-th *. | 
**kind** | **str** |  | 
**temporary** | **bool** | A redirect with 302 instead of 301. | 

## Example

```python
from exponentialcms_client.models.urlaliases_wildcard import UrlaliasesWildcard

# TODO update the JSON string below
json = "{}"
# create an instance of UrlaliasesWildcard from a JSON string
urlaliases_wildcard_instance = UrlaliasesWildcard.from_json(json)
# print the JSON string representation of the object
print(UrlaliasesWildcard.to_json())

# convert the object into a dict
urlaliases_wildcard_dict = urlaliases_wildcard_instance.to_dict()
# create an instance of UrlaliasesWildcard from a dict
urlaliases_wildcard_from_dict = UrlaliasesWildcard.from_dict(urlaliases_wildcard_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


