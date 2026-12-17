# ExportPdfStart


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dry_run** | **bool** |  | 
**plan** | [**ExportPdfPlan**](ExportPdfPlan.md) |  | 
**job** | [**ExportPdfJob**](ExportPdfJob.md) |  | 
**spawned** | **bool** | The worker was started; otherwise the cronjob starts it. | 

## Example

```python
from exponentialcms_client.models.export_pdf_start import ExportPdfStart

# TODO update the JSON string below
json = "{}"
# create an instance of ExportPdfStart from a JSON string
export_pdf_start_instance = ExportPdfStart.from_json(json)
# print the JSON string representation of the object
print(ExportPdfStart.to_json())

# convert the object into a dict
export_pdf_start_dict = export_pdf_start_instance.to_dict()
# create an instance of ExportPdfStart from a dict
export_pdf_start_from_dict = ExportPdfStart.from_dict(export_pdf_start_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


