# UrlaliasesAdded


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**path** | **str** |  | 
**cleaned_from** | **str** | The text asked for, when the cleanup changed it. | 

## Example

```python
from exponentialcms_client.models.urlaliases_added import UrlaliasesAdded

# TODO update the JSON string below
json = "{}"
# create an instance of UrlaliasesAdded from a JSON string
urlaliases_added_instance = UrlaliasesAdded.from_json(json)
# print the JSON string representation of the object
print(UrlaliasesAdded.to_json())

# convert the object into a dict
urlaliases_added_dict = urlaliases_added_instance.to_dict()
# create an instance of UrlaliasesAdded from a dict
urlaliases_added_from_dict = UrlaliasesAdded.from_dict(urlaliases_added_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


