# BulkContentJob


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**state** | **str** |  | 
**description** | **str** |  | 
**mine** | **bool** |  | 
**user_id** | **int** |  | 
**created** | **str** | ISO 8601. | 
**started** | **str** |  | 
**finished** | **str** |  | 
**progress** | [**BulkContentJobProgress**](BulkContentJobProgress.md) |  | 
**error** | **str** |  | 
**params** | **object** | Free form: the parameters or result of the job type. | 
**result** | **object** | Free form: the parameters or result of the job type. | 
**cancel_requested** | **bool** |  | 
**can_cancel** | **bool** |  | 
**can_resume** | **bool** |  | 

## Example

```python
from exponentialcms_client.models.bulk_content_job import BulkContentJob

# TODO update the JSON string below
json = "{}"
# create an instance of BulkContentJob from a JSON string
bulk_content_job_instance = BulkContentJob.from_json(json)
# print the JSON string representation of the object
print(BulkContentJob.to_json())

# convert the object into a dict
bulk_content_job_dict = bulk_content_job_instance.to_dict()
# create an instance of BulkContentJob from a dict
bulk_content_job_from_dict = BulkContentJob.from_dict(bulk_content_job_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


