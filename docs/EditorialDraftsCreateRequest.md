# EditorialDraftsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**from_version** | **int** |  | [optional] 
**language** | **str** |  | [optional] 

## Example

```python
from exponentialcms_client.models.editorial_drafts_create_request import EditorialDraftsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialDraftsCreateRequest from a JSON string
editorial_drafts_create_request_instance = EditorialDraftsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialDraftsCreateRequest.to_json())

# convert the object into a dict
editorial_drafts_create_request_dict = editorial_drafts_create_request_instance.to_dict()
# create an instance of EditorialDraftsCreateRequest from a dict
editorial_drafts_create_request_from_dict = EditorialDraftsCreateRequest.from_dict(editorial_drafts_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


