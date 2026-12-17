# NotificationsPreferences


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[NotificationsTypePreference]**](NotificationsTypePreference.md) |  | 

## Example

```python
from exponentialcms_client.models.notifications_preferences import NotificationsPreferences

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationsPreferences from a JSON string
notifications_preferences_instance = NotificationsPreferences.from_json(json)
# print the JSON string representation of the object
print(NotificationsPreferences.to_json())

# convert the object into a dict
notifications_preferences_dict = notifications_preferences_instance.to_dict()
# create an instance of NotificationsPreferences from a dict
notifications_preferences_from_dict = NotificationsPreferences.from_dict(notifications_preferences_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


