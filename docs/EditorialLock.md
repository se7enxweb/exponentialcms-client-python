# EditorialLock


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**language** | **str** |  | 
**held** | **bool** | Somebody holds the object in the language now. | 
**user_id** | **int** | The holder. | 
**user_name** | **str** |  | 
**acquired** | **str** | ISO 8601. | 
**expires** | **str** | ISO 8601: the lock ends then unless it is extended. | 
**mine** | **bool** |  | 

## Example

```python
from exponentialcms_client.models.editorial_lock import EditorialLock

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialLock from a JSON string
editorial_lock_instance = EditorialLock.from_json(json)
# print the JSON string representation of the object
print(EditorialLock.to_json())

# convert the object into a dict
editorial_lock_dict = editorial_lock_instance.to_dict()
# create an instance of EditorialLock from a dict
editorial_lock_from_dict = EditorialLock.from_dict(editorial_lock_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


