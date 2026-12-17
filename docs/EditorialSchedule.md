# EditorialSchedule


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**publish** | [**EditorialSchedulePublish**](EditorialSchedulePublish.md) |  | 
**take_down** | [**EditorialScheduleTakeDown**](EditorialScheduleTakeDown.md) |  | 

## Example

```python
from exponentialcms_client.models.editorial_schedule import EditorialSchedule

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialSchedule from a JSON string
editorial_schedule_instance = EditorialSchedule.from_json(json)
# print the JSON string representation of the object
print(EditorialSchedule.to_json())

# convert the object into a dict
editorial_schedule_dict = editorial_schedule_instance.to_dict()
# create an instance of EditorialSchedule from a dict
editorial_schedule_from_dict = EditorialSchedule.from_dict(editorial_schedule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


