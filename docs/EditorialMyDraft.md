# EditorialMyDraft


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**version** | **int** |  | 
**status** | **str** |  | 
**creator_id** | **int** |  | 
**mine** | **bool** |  | 
**created** | **str** | ISO 8601. | 
**modified** | **str** | ISO 8601. | 
**initial_language** | **str** |  | 
**languages** | **List[str]** |  | 
**language** | **str** |  | 
**name** | **str** |  | 
**class_identifier** | **str** |  | 

## Example

```python
from exponentialcms_client.models.editorial_my_draft import EditorialMyDraft

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialMyDraft from a JSON string
editorial_my_draft_instance = EditorialMyDraft.from_json(json)
# print the JSON string representation of the object
print(EditorialMyDraft.to_json())

# convert the object into a dict
editorial_my_draft_dict = editorial_my_draft_instance.to_dict()
# create an instance of EditorialMyDraft from a dict
editorial_my_draft_from_dict = EditorialMyDraft.from_dict(editorial_my_draft_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


