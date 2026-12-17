# EditorialLocationRemoveRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**move_to_trash** | **bool** |  | [optional] [default to True]

## Example

```python
from exponentialcms_client.models.editorial_location_remove_request import EditorialLocationRemoveRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialLocationRemoveRequest from a JSON string
editorial_location_remove_request_instance = EditorialLocationRemoveRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialLocationRemoveRequest.to_json())

# convert the object into a dict
editorial_location_remove_request_dict = editorial_location_remove_request_instance.to_dict()
# create an instance of EditorialLocationRemoveRequest from a dict
editorial_location_remove_request_from_dict = EditorialLocationRemoveRequest.from_dict(editorial_location_remove_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


