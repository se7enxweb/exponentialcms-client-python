# BulkContentJobProgress


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**done** | **int** |  | 
**total** | **int** |  | 
**percent** | **int** |  | 
**phase** | **str** |  | 
**message** | **str** |  | 

## Example

```python
from exponentialcms_client.models.bulk_content_job_progress import BulkContentJobProgress

# TODO update the JSON string below
json = "{}"
# create an instance of BulkContentJobProgress from a JSON string
bulk_content_job_progress_instance = BulkContentJobProgress.from_json(json)
# print the JSON string representation of the object
print(BulkContentJobProgress.to_json())

# convert the object into a dict
bulk_content_job_progress_dict = bulk_content_job_progress_instance.to_dict()
# create an instance of BulkContentJobProgress from a dict
bulk_content_job_progress_from_dict = BulkContentJobProgress.from_dict(bulk_content_job_progress_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


