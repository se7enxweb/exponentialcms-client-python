# MigrationRunEntry

A migration as a run recorded it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**source** | **str** |  | 
**state** | **str** |  | 
**file** | **str** |  | 
**started_at** | **str** |  | 
**finished_at** | **str** |  | 
**duration_ms** | **int** |  | 
**run_by** | **str** |  | 
**engine** | **str** |  | 
**message** | **str** |  | 

## Example

```python
from exponentialcms_client.models.migration_run_entry import MigrationRunEntry

# TODO update the JSON string below
json = "{}"
# create an instance of MigrationRunEntry from a JSON string
migration_run_entry_instance = MigrationRunEntry.from_json(json)
# print the JSON string representation of the object
print(MigrationRunEntry.to_json())

# convert the object into a dict
migration_run_entry_dict = migration_run_entry_instance.to_dict()
# create an instance of MigrationRunEntry from a dict
migration_run_entry_from_dict = MigrationRunEntry.from_dict(migration_run_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


