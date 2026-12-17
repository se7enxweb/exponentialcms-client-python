# MigrationStatus

The state of the migrations of the installation, as ./console exp:migration:status tells it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pending** | **int** | Migrations that wait to be applied. | 
**failed** | **int** |  | 
**orphans** | **int** | Records whose migration file is gone. | 
**total** | **int** |  | 
**ready** | **bool** | The tables of the migrations exist. | 
**environment** | **str** |  | 
**engine** | **str** | The database engine: mysql, postgresql, sqlite, oracle, mongodb. | 
**lock** | **str** | Who holds the lock of the installation (empty: nobody). | 
**warnings** | **List[str]** |  | 
**errors** | **List[str]** |  | 

## Example

```python
from exponentialcms_client.models.migration_status import MigrationStatus

# TODO update the JSON string below
json = "{}"
# create an instance of MigrationStatus from a JSON string
migration_status_instance = MigrationStatus.from_json(json)
# print the JSON string representation of the object
print(MigrationStatus.to_json())

# convert the object into a dict
migration_status_dict = migration_status_instance.to_dict()
# create an instance of MigrationStatus from a dict
migration_status_from_dict = MigrationStatus.from_dict(migration_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


