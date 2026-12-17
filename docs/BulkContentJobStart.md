# BulkContentJobStart


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dry_run** | **bool** |  | 
**plan** | [**BulkContentJobPlan**](BulkContentJobPlan.md) |  | 
**job** | [**BulkContentJob**](BulkContentJob.md) |  | 
**spawned** | **bool** | The worker was started; otherwise the cronjob starts it. | 

## Example

```python
from exponentialcms_client.models.bulk_content_job_start import BulkContentJobStart

# TODO update the JSON string below
json = "{}"
# create an instance of BulkContentJobStart from a JSON string
bulk_content_job_start_instance = BulkContentJobStart.from_json(json)
# print the JSON string representation of the object
print(BulkContentJobStart.to_json())

# convert the object into a dict
bulk_content_job_start_dict = bulk_content_job_start_instance.to_dict()
# create an instance of BulkContentJobStart from a dict
bulk_content_job_start_from_dict = BulkContentJobStart.from_dict(bulk_content_job_start_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


