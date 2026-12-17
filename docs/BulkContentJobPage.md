# BulkContentJobPage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[BulkContentJob]**](BulkContentJob.md) |  | 
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 

## Example

```python
from exponentialcms_client.models.bulk_content_job_page import BulkContentJobPage

# TODO update the JSON string below
json = "{}"
# create an instance of BulkContentJobPage from a JSON string
bulk_content_job_page_instance = BulkContentJobPage.from_json(json)
# print the JSON string representation of the object
print(BulkContentJobPage.to_json())

# convert the object into a dict
bulk_content_job_page_dict = bulk_content_job_page_instance.to_dict()
# create an instance of BulkContentJobPage from a dict
bulk_content_job_page_from_dict = BulkContentJobPage.from_dict(bulk_content_job_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


