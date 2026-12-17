# NotificationsPreferencesSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**channel** | **str** |  | 
**enabled** | **bool** |  | 

## Example

```python
from exponentialcms_client.models.notifications_preferences_set_request import NotificationsPreferencesSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationsPreferencesSetRequest from a JSON string
notifications_preferences_set_request_instance = NotificationsPreferencesSetRequest.from_json(json)
# print the JSON string representation of the object
print(NotificationsPreferencesSetRequest.to_json())

# convert the object into a dict
notifications_preferences_set_request_dict = notifications_preferences_set_request_instance.to_dict()
# create an instance of NotificationsPreferencesSetRequest from a dict
notifications_preferences_set_request_from_dict = NotificationsPreferencesSetRequest.from_dict(notifications_preferences_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


