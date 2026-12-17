# EditorialInbox


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[EditorialInboxItem]**](EditorialInboxItem.md) |  | 
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**waiting** | **int** |  | 
**waiting_for_me** | **int** |  | 
**unread_items** | **int** |  | 

## Example

```python
from exponentialcms_client.models.editorial_inbox import EditorialInbox

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialInbox from a JSON string
editorial_inbox_instance = EditorialInbox.from_json(json)
# print the JSON string representation of the object
print(EditorialInbox.to_json())

# convert the object into a dict
editorial_inbox_dict = editorial_inbox_instance.to_dict()
# create an instance of EditorialInbox from a dict
editorial_inbox_from_dict = EditorialInbox.from_dict(editorial_inbox_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


