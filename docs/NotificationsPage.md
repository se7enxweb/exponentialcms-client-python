# NotificationsPage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[NotificationsNotification]**](NotificationsNotification.md) |  | 
**total** | **int** |  | 
**unread** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 

## Example

```python
from exponentialcms_client.models.notifications_page import NotificationsPage

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationsPage from a JSON string
notifications_page_instance = NotificationsPage.from_json(json)
# print the JSON string representation of the object
print(NotificationsPage.to_json())

# convert the object into a dict
notifications_page_dict = notifications_page_instance.to_dict()
# create an instance of NotificationsPage from a dict
notifications_page_from_dict = NotificationsPage.from_dict(notifications_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


