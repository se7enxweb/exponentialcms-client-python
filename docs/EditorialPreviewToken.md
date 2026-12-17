# EditorialPreviewToken


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token** | **str** |  | 
**expires** | **str** | ISO 8601. | 
**content_id** | **int** |  | 
**version** | **int** |  | 
**language** | **str** |  | 

## Example

```python
from exponentialcms_client.models.editorial_preview_token import EditorialPreviewToken

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialPreviewToken from a JSON string
editorial_preview_token_instance = EditorialPreviewToken.from_json(json)
# print the JSON string representation of the object
print(EditorialPreviewToken.to_json())

# convert the object into a dict
editorial_preview_token_dict = editorial_preview_token_instance.to_dict()
# create an instance of EditorialPreviewToken from a dict
editorial_preview_token_from_dict = EditorialPreviewToken.from_dict(editorial_preview_token_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


