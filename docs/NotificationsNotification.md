# NotificationsNotification


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**type** | **str** |  | 
**label** | **str** | The name of the type. | 
**source** | **str** |  | 
**reference** | **str** |  | 
**created** | **str** | ISO 8601. | 
**read** | **bool** |  | 
**title** | **str** |  | 
**text** | **str** |  | 
**url** | **str** | A path of this site; empty for content that is gone or hidden from the requester. | 

## Example

```python
from exponentialcms_client.models.notifications_notification import NotificationsNotification

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationsNotification from a JSON string
notifications_notification_instance = NotificationsNotification.from_json(json)
# print the JSON string representation of the object
print(NotificationsNotification.to_json())

# convert the object into a dict
notifications_notification_dict = notifications_notification_instance.to_dict()
# create an instance of NotificationsNotification from a dict
notifications_notification_from_dict = NotificationsNotification.from_dict(notifications_notification_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


