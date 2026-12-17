# BulkContentJobDownload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The file, without signing in, until expires: a capability, do not share it. | 
**expires** | **str** | ISO 8601. | 
**name** | **str** |  | 
**format** | **str** |  | 
**bytes** | **int** |  | 
**sha256** | **str** |  | 

## Example

```python
from exponentialcms_client.models.bulk_content_job_download import BulkContentJobDownload

# TODO update the JSON string below
json = "{}"
# create an instance of BulkContentJobDownload from a JSON string
bulk_content_job_download_instance = BulkContentJobDownload.from_json(json)
# print the JSON string representation of the object
print(BulkContentJobDownload.to_json())

# convert the object into a dict
bulk_content_job_download_dict = bulk_content_job_download_instance.to_dict()
# create an instance of BulkContentJobDownload from a dict
bulk_content_job_download_from_dict = BulkContentJobDownload.from_dict(bulk_content_job_download_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


