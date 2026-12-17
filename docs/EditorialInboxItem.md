# EditorialInboxItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**type** | **str** |  | 
**type_name** | **str** |  | 
**state** | **str** |  | 
**title** | **str** |  | 
**object_id** | **int** |  | 
**version** | **int** |  | 
**author_id** | **int** |  | 
**is_creator** | **bool** |  | 
**is_approver** | **bool** |  | 
**unread** | **bool** |  | 
**unread_messages** | **int** |  | 
**message_count** | **int** |  | 
**group_id** | **int** |  | 
**created** | **str** | ISO 8601. | 
**modified** | **str** | ISO 8601. | 

## Example

```python
from exponentialcms_client.models.editorial_inbox_item import EditorialInboxItem

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialInboxItem from a JSON string
editorial_inbox_item_instance = EditorialInboxItem.from_json(json)
# print the JSON string representation of the object
print(EditorialInboxItem.to_json())

# convert the object into a dict
editorial_inbox_item_dict = editorial_inbox_item_instance.to_dict()
# create an instance of EditorialInboxItem from a dict
editorial_inbox_item_from_dict = EditorialInboxItem.from_dict(editorial_inbox_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


