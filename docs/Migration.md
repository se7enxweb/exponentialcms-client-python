# Migration

A migration (or an upgrade step of the kernel) and its state.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**source** | **str** | kernel, site, or the extension it comes from. | 
**description** | **str** |  | 
**stage** | **str** |  | 
**file** | **str** | The file, relative to the root of the installation. | 
**state** | **str** | done, pending, not-needed, failed or unknown. | 
**detail** | **str** |  | 
**changed** | **bool** | The file changed after it was applied. | 
**run_id** | **str** | The run that recorded it last. | 
**finished_at** | **str** | When that run finished it (ISO 8601). | 

## Example

```python
from exponentialcms_client.models.migration import Migration

# TODO update the JSON string below
json = "{}"
# create an instance of Migration from a JSON string
migration_instance = Migration.from_json(json)
# print the JSON string representation of the object
print(Migration.to_json())

# convert the object into a dict
migration_dict = migration_instance.to_dict()
# create an instance of Migration from a dict
migration_from_dict = Migration.from_dict(migration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


