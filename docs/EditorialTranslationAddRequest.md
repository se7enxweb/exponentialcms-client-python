# EditorialTranslationAddRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fields** | [**List[EditorialField]**](EditorialField.md) |  | [optional] 
**publish** | **bool** |  | [optional] [default to True]

## Example

```python
from exponentialcms_client.models.editorial_translation_add_request import EditorialTranslationAddRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialTranslationAddRequest from a JSON string
editorial_translation_add_request_instance = EditorialTranslationAddRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialTranslationAddRequest.to_json())

# convert the object into a dict
editorial_translation_add_request_dict = editorial_translation_add_request_instance.to_dict()
# create an instance of EditorialTranslationAddRequest from a dict
editorial_translation_add_request_from_dict = EditorialTranslationAddRequest.from_dict(editorial_translation_add_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


