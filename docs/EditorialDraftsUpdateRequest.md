# EditorialDraftsUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fields** | [**List[EditorialField]**](EditorialField.md) |  | 
**language** | **str** | A translation of the draft (default: the language the draft was made in). | [optional] 

## Example

```python
from exponentialcms_client.models.editorial_drafts_update_request import EditorialDraftsUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialDraftsUpdateRequest from a JSON string
editorial_drafts_update_request_instance = EditorialDraftsUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialDraftsUpdateRequest.to_json())

# convert the object into a dict
editorial_drafts_update_request_dict = editorial_drafts_update_request_instance.to_dict()
# create an instance of EditorialDraftsUpdateRequest from a dict
editorial_drafts_update_request_from_dict = EditorialDraftsUpdateRequest.from_dict(editorial_drafts_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


