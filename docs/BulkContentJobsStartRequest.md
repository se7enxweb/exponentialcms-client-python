# BulkContentJobsStartRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | A type of bulkContentJobTypes. | 
**params** | **object** | The parameters of the type (bulkContentJobTypes). | 
**dry_run** | **bool** |  | [optional] [default to False]

## Example

```python
from exponentialcms_client.models.bulk_content_jobs_start_request import BulkContentJobsStartRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BulkContentJobsStartRequest from a JSON string
bulk_content_jobs_start_request_instance = BulkContentJobsStartRequest.from_json(json)
# print the JSON string representation of the object
print(BulkContentJobsStartRequest.to_json())

# convert the object into a dict
bulk_content_jobs_start_request_dict = bulk_content_jobs_start_request_instance.to_dict()
# create an instance of BulkContentJobsStartRequest from a dict
bulk_content_jobs_start_request_from_dict = BulkContentJobsStartRequest.from_dict(bulk_content_jobs_start_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


