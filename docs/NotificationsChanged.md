# NotificationsChanged


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**changed** | **int** | How many notifications changed. | 
**unread** | **int** |  | 

## Example

```python
from exponentialcms_client.models.notifications_changed import NotificationsChanged

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationsChanged from a JSON string
notifications_changed_instance = NotificationsChanged.from_json(json)
# print the JSON string representation of the object
print(NotificationsChanged.to_json())

# convert the object into a dict
notifications_changed_dict = notifications_changed_instance.to_dict()
# create an instance of NotificationsChanged from a dict
notifications_changed_from_dict = NotificationsChanged.from_dict(notifications_changed_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


