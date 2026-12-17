# EditorialScheduleSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**publish_at** | **datetime** | ISO 8601; null or missing: now (a future date the draft carries is set to now). | [optional] 
**take_down_at** | **datetime** | ISO 8601; missing: left as it is; null: cleared. | [optional] 
**publish** | **bool** | Publish the draft through content/publish: it waits for a future publish date. | [optional] [default to False]

## Example

```python
from exponentialcms_client.models.editorial_schedule_set_request import EditorialScheduleSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialScheduleSetRequest from a JSON string
editorial_schedule_set_request_instance = EditorialScheduleSetRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialScheduleSetRequest.to_json())

# convert the object into a dict
editorial_schedule_set_request_dict = editorial_schedule_set_request_instance.to_dict()
# create an instance of EditorialScheduleSetRequest from a dict
editorial_schedule_set_request_from_dict = EditorialScheduleSetRequest.from_dict(editorial_schedule_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


