# ObjectsPurged


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**purged** | **int** | Objects purged for good. | 
**skipped** | **List[int]** | Ids that are not in the trash: untouched. | 

## Example

```python
from exponentialcms_client.models.objects_purged import ObjectsPurged

# TODO update the JSON string below
json = "{}"
# create an instance of ObjectsPurged from a JSON string
objects_purged_instance = ObjectsPurged.from_json(json)
# print the JSON string representation of the object
print(ObjectsPurged.to_json())

# convert the object into a dict
objects_purged_dict = objects_purged_instance.to_dict()
# create an instance of ObjectsPurged from a dict
objects_purged_from_dict = ObjectsPurged.from_dict(objects_purged_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


