# EditorialContentCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**parent_node_id** | **int** |  | 
**class_identifier** | **str** |  | 
**fields** | [**List[EditorialField]**](EditorialField.md) |  | 
**language** | **str** |  | [optional] 
**remote_id** | **str** |  | [optional] 
**publish** | **bool** | true: publish through content/publish. | [optional] [default to False]

## Example

```python
from exponentialcms_client.models.editorial_content_create_request import EditorialContentCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialContentCreateRequest from a JSON string
editorial_content_create_request_instance = EditorialContentCreateRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialContentCreateRequest.to_json())

# convert the object into a dict
editorial_content_create_request_dict = editorial_content_create_request_instance.to_dict()
# create an instance of EditorialContentCreateRequest from a dict
editorial_content_create_request_from_dict = EditorialContentCreateRequest.from_dict(editorial_content_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


