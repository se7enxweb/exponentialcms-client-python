# EditorialLockAcquireRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**language** | **str** | Default: the object&#39;s main language. | [optional] 

## Example

```python
from exponentialcms_client.models.editorial_lock_acquire_request import EditorialLockAcquireRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialLockAcquireRequest from a JSON string
editorial_lock_acquire_request_instance = EditorialLockAcquireRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialLockAcquireRequest.to_json())

# convert the object into a dict
editorial_lock_acquire_request_dict = editorial_lock_acquire_request_instance.to_dict()
# create an instance of EditorialLockAcquireRequest from a dict
editorial_lock_acquire_request_from_dict = EditorialLockAcquireRequest.from_dict(editorial_lock_acquire_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


