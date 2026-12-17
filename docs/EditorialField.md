# EditorialField

A field to write (the GraphQL FieldInput without upload).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** | The attribute identifier. | 
**value** | **str** | The value in the string format of the datatype. | [optional] 
**format** | **str** | Rich text only: TEXT or HTML. | [optional] [default to 'RAW']

## Example

```python
from exponentialcms_client.models.editorial_field import EditorialField

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialField from a JSON string
editorial_field_instance = EditorialField.from_json(json)
# print the JSON string representation of the object
print(EditorialField.to_json())

# convert the object into a dict
editorial_field_dict = editorial_field_instance.to_dict()
# create an instance of EditorialField from a dict
editorial_field_from_dict = EditorialField.from_dict(editorial_field_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


