# CollaborationItems


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[CollaborationItem]**](CollaborationItem.md) |  | 
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**unread_items** | **int** | Every unread item of the requester, whatever the filters. | 

## Example

```python
from exponentialcms_client.models.collaboration_items import CollaborationItems

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationItems from a JSON string
collaboration_items_instance = CollaborationItems.from_json(json)
# print the JSON string representation of the object
print(CollaborationItems.to_json())

# convert the object into a dict
collaboration_items_dict = collaboration_items_instance.to_dict()
# create an instance of CollaborationItems from a dict
collaboration_items_from_dict = CollaborationItems.from_dict(collaboration_items_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


