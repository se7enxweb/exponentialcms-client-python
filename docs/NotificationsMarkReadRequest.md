# NotificationsMarkReadRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**read** | **bool** |  | [optional] [default to True]

## Example

```python
from exponentialcms_client.models.notifications_mark_read_request import NotificationsMarkReadRequest

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationsMarkReadRequest from a JSON string
notifications_mark_read_request_instance = NotificationsMarkReadRequest.from_json(json)
# print the JSON string representation of the object
print(NotificationsMarkReadRequest.to_json())

# convert the object into a dict
notifications_mark_read_request_dict = notifications_mark_read_request_instance.to_dict()
# create an instance of NotificationsMarkReadRequest from a dict
notifications_mark_read_request_from_dict = NotificationsMarkReadRequest.from_dict(notifications_mark_read_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


