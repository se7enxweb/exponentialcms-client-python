# ExportPdfPlan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** |  | 
**nodes** | **int** | The nodes the PDF draws. | 
**node_id** | **int** |  | 
**tree** | **bool** |  | 
**classes** | **List[str]** |  | 
**title** | **str** |  | 

## Example

```python
from exponentialcms_client.models.export_pdf_plan import ExportPdfPlan

# TODO update the JSON string below
json = "{}"
# create an instance of ExportPdfPlan from a JSON string
export_pdf_plan_instance = ExportPdfPlan.from_json(json)
# print the JSON string representation of the object
print(ExportPdfPlan.to_json())

# convert the object into a dict
export_pdf_plan_dict = export_pdf_plan_instance.to_dict()
# create an instance of ExportPdfPlan from a dict
export_pdf_plan_from_dict = ExportPdfPlan.from_dict(export_pdf_plan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


