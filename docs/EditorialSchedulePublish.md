# EditorialSchedulePublish

Publish at: the date of the newest draft, which a wait-until-date event waits for.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**available** | **bool** |  | 
**var_field** | **str** |  | 
**precision** | **str** | date or datetime. | 
**why** | **str** | Why not: no_wait_event, no_hide_setting. | 
**at** | **str** | The date the field carries (ISO 8601). | 

## Example

```python
from exponentialcms_client.models.editorial_schedule_publish import EditorialSchedulePublish

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialSchedulePublish from a JSON string
editorial_schedule_publish_instance = EditorialSchedulePublish.from_json(json)
# print the JSON string representation of the object
print(EditorialSchedulePublish.to_json())

# convert the object into a dict
editorial_schedule_publish_dict = editorial_schedule_publish_instance.to_dict()
# create an instance of EditorialSchedulePublish from a dict
editorial_schedule_publish_from_dict = EditorialSchedulePublish.from_dict(editorial_schedule_publish_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


