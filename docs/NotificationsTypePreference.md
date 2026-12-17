# NotificationsTypePreference


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**label** | **str** |  | 
**channels** | [**List[NotificationsChannelPreference]**](NotificationsChannelPreference.md) | The channels the site sends the type to; only these can be switched. | 

## Example

```python
from exponentialcms_client.models.notifications_type_preference import NotificationsTypePreference

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationsTypePreference from a JSON string
notifications_type_preference_instance = NotificationsTypePreference.from_json(json)
# print the JSON string representation of the object
print(NotificationsTypePreference.to_json())

# convert the object into a dict
notifications_type_preference_dict = notifications_type_preference_instance.to_dict()
# create an instance of NotificationsTypePreference from a dict
notifications_type_preference_from_dict = NotificationsTypePreference.from_dict(notifications_type_preference_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


