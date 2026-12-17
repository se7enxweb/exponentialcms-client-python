# BulkContentJobPlan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**description** | **str** |  | 
**nodes** | **int** | The nodes the operation touches. | 
**default_mode** | **str** | What the admin would do ([ContentJobSettings] SynchronousLimit); the API always runs a job. | 
**now_allowed** | **bool** |  | 
**locks** | [**List[BulkContentJobLock]**](BulkContentJobLock.md) |  | 
**locked_by** | **str** | The job that holds one of the locks now: the job would be refused. | 
**params** | **object** | Free form: the parameters or result of the job type. | 

## Example

```python
from exponentialcms_client.models.bulk_content_job_plan import BulkContentJobPlan

# TODO update the JSON string below
json = "{}"
# create an instance of BulkContentJobPlan from a JSON string
bulk_content_job_plan_instance = BulkContentJobPlan.from_json(json)
# print the JSON string representation of the object
print(BulkContentJobPlan.to_json())

# convert the object into a dict
bulk_content_job_plan_dict = bulk_content_job_plan_instance.to_dict()
# create an instance of BulkContentJobPlan from a dict
bulk_content_job_plan_from_dict = BulkContentJobPlan.from_dict(bulk_content_job_plan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


