# ExportPdfDownload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The PDF, without signing in, until expires: a capability, do not share it. | 
**expires** | **str** | ISO 8601. | 
**name** | **str** |  | 
**bytes** | **int** |  | 
**sha256** | **str** |  | 

## Example

```python
from exponentialcms_client.models.export_pdf_download import ExportPdfDownload

# TODO update the JSON string below
json = "{}"
# create an instance of ExportPdfDownload from a JSON string
export_pdf_download_instance = ExportPdfDownload.from_json(json)
# print the JSON string representation of the object
print(ExportPdfDownload.to_json())

# convert the object into a dict
export_pdf_download_dict = export_pdf_download_instance.to_dict()
# create an instance of ExportPdfDownload from a dict
export_pdf_download_from_dict = ExportPdfDownload.from_dict(export_pdf_download_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


