# NotificationsMarkAllReadRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | A notification type, &lt;source&gt;.&lt;event&gt; (search.saved_matched ...). | [optional] 
**source** | **str** |  | [optional] 

## Example

```python
from exponentialcms_client.models.notifications_mark_all_read_request import NotificationsMarkAllReadRequest

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationsMarkAllReadRequest from a JSON string
notifications_mark_all_read_request_instance = NotificationsMarkAllReadRequest.from_json(json)
# print the JSON string representation of the object
print(NotificationsMarkAllReadRequest.to_json())

# convert the object into a dict
notifications_mark_all_read_request_dict = notifications_mark_all_read_request_instance.to_dict()
# create an instance of NotificationsMarkAllReadRequest from a dict
notifications_mark_all_read_request_from_dict = NotificationsMarkAllReadRequest.from_dict(notifications_mark_all_read_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


