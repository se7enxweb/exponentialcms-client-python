# NotificationsType


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**label** | **str** |  | 
**channels** | **List[str]** | Where a notification of the type goes here (usernotification.ini [Subscriptions]). | 

## Example

```python
from exponentialcms_client.models.notifications_type import NotificationsType

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationsType from a JSON string
notifications_type_instance = NotificationsType.from_json(json)
# print the JSON string representation of the object
print(NotificationsType.to_json())

# convert the object into a dict
notifications_type_dict = notifications_type_instance.to_dict()
# create an instance of NotificationsType from a dict
notifications_type_from_dict = NotificationsType.from_dict(notifications_type_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


