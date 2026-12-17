# ExportPdfRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**tree** | **bool** | The children too (one level), as a tree export of Setup &gt; PDF export. | [optional] [default to False]
**classes** | **List[str]** | The classes of the children a tree takes (default: every class). | [optional] 
**title** | **str** | A front page with this title (default: none). | [optional] 
**dry_run** | **bool** |  | [optional] [default to False]

## Example

```python
from exponentialcms_client.models.export_pdf_request import ExportPdfRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ExportPdfRequest from a JSON string
export_pdf_request_instance = ExportPdfRequest.from_json(json)
# print the JSON string representation of the object
print(ExportPdfRequest.to_json())

# convert the object into a dict
export_pdf_request_dict = export_pdf_request_instance.to_dict()
# create an instance of ExportPdfRequest from a dict
export_pdf_request_from_dict = ExportPdfRequest.from_dict(export_pdf_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


