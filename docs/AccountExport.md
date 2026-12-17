# AccountExport


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**format** | **str** |  | 
**exported** | **str** | ISO 8601. | 
**account** | [**AccountExportRow**](AccountExportRow.md) |  | 

## Example

```python
from exponentialcms_client.models.account_export import AccountExport

# TODO update the JSON string below
json = "{}"
# create an instance of AccountExport from a JSON string
account_export_instance = AccountExport.from_json(json)
# print the JSON string representation of the object
print(AccountExport.to_json())

# convert the object into a dict
account_export_dict = account_export_instance.to_dict()
# create an instance of AccountExport from a dict
account_export_from_dict = AccountExport.from_dict(account_export_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


