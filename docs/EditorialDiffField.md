# EditorialDiffField


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | 
**datatype** | **str** |  | 
**var_from** | **str** | The field in the datatype&#39;s string form (null: not in that version). | 
**to** | **str** |  | 
**changed** | **bool** |  | 

## Example

```python
from exponentialcms_client.models.editorial_diff_field import EditorialDiffField

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialDiffField from a JSON string
editorial_diff_field_instance = EditorialDiffField.from_json(json)
# print the JSON string representation of the object
print(EditorialDiffField.to_json())

# convert the object into a dict
editorial_diff_field_dict = editorial_diff_field_instance.to_dict()
# create an instance of EditorialDiffField from a dict
editorial_diff_field_from_dict = EditorialDiffField.from_dict(editorial_diff_field_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


