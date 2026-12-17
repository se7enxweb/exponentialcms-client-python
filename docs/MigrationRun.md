# MigrationRun

A run of migrations (or a rollback).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**state** | **str** |  | 
**started_at** | **str** |  | 
**finished_at** | **str** |  | 
**run_by** | **str** | Who ran it: cli or web, and the system user. | 
**environment** | **str** |  | 
**caption_before** | **str** | The caption taken before the run. | 
**caption_after** | **str** |  | 
**commit_id** | **str** |  | 
**tag_name** | **str** |  | 
**push_state** | **str** |  | 
**message** | **str** |  | 
**migrations** | [**List[MigrationRunEntry]**](MigrationRunEntry.md) | The migrations the run wrote (only when one run is asked for: migrationRun). | 

## Example

```python
from exponentialcms_client.models.migration_run import MigrationRun

# TODO update the JSON string below
json = "{}"
# create an instance of MigrationRun from a JSON string
migration_run_instance = MigrationRun.from_json(json)
# print the JSON string representation of the object
print(MigrationRun.to_json())

# convert the object into a dict
migration_run_dict = migration_run_instance.to_dict()
# create an instance of MigrationRun from a dict
migration_run_from_dict = MigrationRun.from_dict(migration_run_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


