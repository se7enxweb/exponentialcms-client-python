# EditorialVersionPage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[EditorialVersion]**](EditorialVersion.md) |  | 
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 

## Example

```python
from exponentialcms_client.models.editorial_version_page import EditorialVersionPage

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialVersionPage from a JSON string
editorial_version_page_instance = EditorialVersionPage.from_json(json)
# print the JSON string representation of the object
print(EditorialVersionPage.to_json())

# convert the object into a dict
editorial_version_page_dict = editorial_version_page_instance.to_dict()
# create an instance of EditorialVersionPage from a dict
editorial_version_page_from_dict = EditorialVersionPage.from_dict(editorial_version_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


