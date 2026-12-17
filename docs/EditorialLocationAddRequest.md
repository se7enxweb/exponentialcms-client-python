# EditorialLocationAddRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**parent_node_id** | **int** |  | 

## Example

```python
from exponentialcms_client.models.editorial_location_add_request import EditorialLocationAddRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialLocationAddRequest from a JSON string
editorial_location_add_request_instance = EditorialLocationAddRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialLocationAddRequest.to_json())

# convert the object into a dict
editorial_location_add_request_dict = editorial_location_add_request_instance.to_dict()
# create an instance of EditorialLocationAddRequest from a dict
editorial_location_add_request_from_dict = EditorialLocationAddRequest.from_dict(editorial_location_add_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


