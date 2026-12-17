# EditorialEditing


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**minutes** | **int** | A draft changed within these minutes counts. | 
**items** | [**List[EditorialEditingItem]**](EditorialEditingItem.md) |  | 

## Example

```python
from exponentialcms_client.models.editorial_editing import EditorialEditing

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialEditing from a JSON string
editorial_editing_instance = EditorialEditing.from_json(json)
# print the JSON string representation of the object
print(EditorialEditing.to_json())

# convert the object into a dict
editorial_editing_dict = editorial_editing_instance.to_dict()
# create an instance of EditorialEditing from a dict
editorial_editing_from_dict = EditorialEditing.from_dict(editorial_editing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


