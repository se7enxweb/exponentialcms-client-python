# EditorialScheduleTakeDown

Take down at: the date of the published version, which the hide cronjob reads.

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
from exponentialcms_client.models.editorial_schedule_take_down import EditorialScheduleTakeDown

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialScheduleTakeDown from a JSON string
editorial_schedule_take_down_instance = EditorialScheduleTakeDown.from_json(json)
# print the JSON string representation of the object
print(EditorialScheduleTakeDown.to_json())

# convert the object into a dict
editorial_schedule_take_down_dict = editorial_schedule_take_down_instance.to_dict()
# create an instance of EditorialScheduleTakeDown from a dict
editorial_schedule_take_down_from_dict = EditorialScheduleTakeDown.from_dict(editorial_schedule_take_down_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


