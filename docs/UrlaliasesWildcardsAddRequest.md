# UrlaliasesWildcardsAddRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source** | **str** |  | 
**destination** | **str** |  | 
**redirect** | **bool** | true: the visitor is redirected (301); false: the destination is shown at the address. | [optional] [default to False]

## Example

```python
from exponentialcms_client.models.urlaliases_wildcards_add_request import UrlaliasesWildcardsAddRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UrlaliasesWildcardsAddRequest from a JSON string
urlaliases_wildcards_add_request_instance = UrlaliasesWildcardsAddRequest.from_json(json)
# print the JSON string representation of the object
print(UrlaliasesWildcardsAddRequest.to_json())

# convert the object into a dict
urlaliases_wildcards_add_request_dict = urlaliases_wildcards_add_request_instance.to_dict()
# create an instance of UrlaliasesWildcardsAddRequest from a dict
urlaliases_wildcards_add_request_from_dict = UrlaliasesWildcardsAddRequest.from_dict(urlaliases_wildcards_add_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


