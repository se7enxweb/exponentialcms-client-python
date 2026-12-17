# ExportPdfJob


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**state** | **str** |  | 
**node_id** | **int** |  | 
**tree** | **bool** |  | 
**mine** | **bool** |  | 
**created** | **str** | ISO 8601. | 
**finished** | **str** |  | 
**done** | **int** |  | 
**total** | **int** |  | 
**percent** | **int** |  | 
**error** | **str** |  | 
**bytes** | **int** | The size of the PDF once it is done. | 

## Example

```python
from exponentialcms_client.models.export_pdf_job import ExportPdfJob

# TODO update the JSON string below
json = "{}"
# create an instance of ExportPdfJob from a JSON string
export_pdf_job_instance = ExportPdfJob.from_json(json)
# print the JSON string representation of the object
print(ExportPdfJob.to_json())

# convert the object into a dict
export_pdf_job_dict = export_pdf_job_instance.to_dict()
# create an instance of ExportPdfJob from a dict
export_pdf_job_from_dict = ExportPdfJob.from_dict(export_pdf_job_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


