# EditorialPreviewTokenRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**language** | **str** |  | [optional] 
**ttl** | **int** | Seconds (at most MaxPreviewTokenTtl). | [optional] 

## Example

```python
from exponentialcms_client.models.editorial_preview_token_request import EditorialPreviewTokenRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialPreviewTokenRequest from a JSON string
editorial_preview_token_request_instance = EditorialPreviewTokenRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialPreviewTokenRequest.to_json())

# convert the object into a dict
editorial_preview_token_request_dict = editorial_preview_token_request_instance.to_dict()
# create an instance of EditorialPreviewTokenRequest from a dict
editorial_preview_token_request_from_dict = EditorialPreviewTokenRequest.from_dict(editorial_preview_token_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


