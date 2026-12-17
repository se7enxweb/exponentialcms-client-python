# EditorialDiff


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_id** | **int** |  | 
**var_from** | **int** |  | 
**to** | **int** |  | 
**language** | **str** |  | 
**changed** | **int** | How many fields differ. | 
**fields** | [**List[EditorialDiffField]**](EditorialDiffField.md) |  | 

## Example

```python
from exponentialcms_client.models.editorial_diff import EditorialDiff

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialDiff from a JSON string
editorial_diff_instance = EditorialDiff.from_json(json)
# print the JSON string representation of the object
print(EditorialDiff.to_json())

# convert the object into a dict
editorial_diff_dict = editorial_diff_instance.to_dict()
# create an instance of EditorialDiff from a dict
editorial_diff_from_dict = EditorialDiff.from_dict(editorial_diff_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


