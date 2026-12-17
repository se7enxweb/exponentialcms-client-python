# AccountExportRow

The columns of exp:user:export; never a password or its hash.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**login** | **str** |  | 
**email** | **str** |  | 
**first_name** | **str** |  | 
**last_name** | **str** |  | 
**name** | **str** |  | 
**enabled** | **bool** |  | 
**states** | **str** | Separated by |. | 
**groups** | **str** | Node ids separated by |. | 
**main_group** | **int** |  | 
**last_visit** | **str** |  | 
**login_count** | **int** |  | 

## Example

```python
from exponentialcms_client.models.account_export_row import AccountExportRow

# TODO update the JSON string below
json = "{}"
# create an instance of AccountExportRow from a JSON string
account_export_row_instance = AccountExportRow.from_json(json)
# print the JSON string representation of the object
print(AccountExportRow.to_json())

# convert the object into a dict
account_export_row_dict = account_export_row_instance.to_dict()
# create an instance of AccountExportRow from a dict
account_export_row_from_dict = AccountExportRow.from_dict(account_export_row_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


