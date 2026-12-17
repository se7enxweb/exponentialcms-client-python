# BulkContentJobLock


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** |  | 
**mode** | **str** |  | 

## Example

```python
from exponentialcms_client.models.bulk_content_job_lock import BulkContentJobLock

# TODO update the JSON string below
json = "{}"
# create an instance of BulkContentJobLock from a JSON string
bulk_content_job_lock_instance = BulkContentJobLock.from_json(json)
# print the JSON string representation of the object
print(BulkContentJobLock.to_json())

# convert the object into a dict
bulk_content_job_lock_dict = bulk_content_job_lock_instance.to_dict()
# create an instance of BulkContentJobLock from a dict
bulk_content_job_lock_from_dict = BulkContentJobLock.from_dict(bulk_content_job_lock_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


