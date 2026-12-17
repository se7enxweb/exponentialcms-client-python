# EditorialScheduleResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**version** | **int** |  | 
**publish_at** | **str** | The publish date the draft carries now (ISO 8601). | 
**take_down_at** | **str** | The take-down date the draft carries now. | 
**deferred** | **bool** | Publishing waits for the publish date. | 
**status** | **str** | draft: not published (publish false); pending: waiting for the date or an approval. | 

## Example

```python
from exponentialcms_client.models.editorial_schedule_result import EditorialScheduleResult

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialScheduleResult from a JSON string
editorial_schedule_result_instance = EditorialScheduleResult.from_json(json)
# print the JSON string representation of the object
print(EditorialScheduleResult.to_json())

# convert the object into a dict
editorial_schedule_result_dict = editorial_schedule_result_instance.to_dict()
# create an instance of EditorialScheduleResult from a dict
editorial_schedule_result_from_dict = EditorialScheduleResult.from_dict(editorial_schedule_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


