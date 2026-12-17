# EditorialMyDraftPage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[EditorialMyDraft]**](EditorialMyDraft.md) |  | 
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 

## Example

```python
from exponentialcms_client.models.editorial_my_draft_page import EditorialMyDraftPage

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialMyDraftPage from a JSON string
editorial_my_draft_page_instance = EditorialMyDraftPage.from_json(json)
# print the JSON string representation of the object
print(EditorialMyDraftPage.to_json())

# convert the object into a dict
editorial_my_draft_page_dict = editorial_my_draft_page_instance.to_dict()
# create an instance of EditorialMyDraftPage from a dict
editorial_my_draft_page_from_dict = EditorialMyDraftPage.from_dict(editorial_my_draft_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


