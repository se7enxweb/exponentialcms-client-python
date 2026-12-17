# EditorialCapabilities


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mutations_enabled** | **bool** | graphql.ini MutationsEnabled. | 
**draft_editing** | **bool** | graphql.ini DraftEditing. | 
**edit_locks** | **bool** | content.ini [EditLockSettings] Enabled. | 
**max_upload_size** | **int** | Bytes (graphql.ini MaxUploadSize). | 
**languages** | **List[str]** | SiteLanguageList, by priority. | 

## Example

```python
from exponentialcms_client.models.editorial_capabilities import EditorialCapabilities

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialCapabilities from a JSON string
editorial_capabilities_instance = EditorialCapabilities.from_json(json)
# print the JSON string representation of the object
print(EditorialCapabilities.to_json())

# convert the object into a dict
editorial_capabilities_dict = editorial_capabilities_instance.to_dict()
# create an instance of EditorialCapabilities from a dict
editorial_capabilities_from_dict = EditorialCapabilities.from_dict(editorial_capabilities_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


