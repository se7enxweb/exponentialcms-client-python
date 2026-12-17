# UrlaliasesWildcards


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**items** | [**List[UrlaliasesWildcard]**](UrlaliasesWildcard.md) |  | 

## Example

```python
from exponentialcms_client.models.urlaliases_wildcards import UrlaliasesWildcards

# TODO update the JSON string below
json = "{}"
# create an instance of UrlaliasesWildcards from a JSON string
urlaliases_wildcards_instance = UrlaliasesWildcards.from_json(json)
# print the JSON string representation of the object
print(UrlaliasesWildcards.to_json())

# convert the object into a dict
urlaliases_wildcards_dict = urlaliases_wildcards_instance.to_dict()
# create an instance of UrlaliasesWildcards from a dict
urlaliases_wildcards_from_dict = UrlaliasesWildcards.from_dict(urlaliases_wildcards_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


