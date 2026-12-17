# NotificationsChannelPreference


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**channel** | **str** |  | 
**enabled** | **bool** | The requester gets notifications of the type on this channel. | 
**required** | **bool** | Cannot be switched off (the system channel: the list and the bell). | 
**available** | **bool** | The channel works on this installation now (an e-mail transport is set up ...). | 

## Example

```python
from exponentialcms_client.models.notifications_channel_preference import NotificationsChannelPreference

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationsChannelPreference from a JSON string
notifications_channel_preference_instance = NotificationsChannelPreference.from_json(json)
# print the JSON string representation of the object
print(NotificationsChannelPreference.to_json())

# convert the object into a dict
notifications_channel_preference_dict = notifications_channel_preference_instance.to_dict()
# create an instance of NotificationsChannelPreference from a dict
notifications_channel_preference_from_dict = NotificationsChannelPreference.from_dict(notifications_channel_preference_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


