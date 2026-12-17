# EditorialContentResult

What a change did (the GraphQL ContentPayload without content).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** | PENDING: a workflow holds it; CANCELLED: nothing changed. | 
**content_id** | **int** |  | 
**node_id** | **int** | The location changed or made. | 
**version** | **int** |  | 

## Example

```python
from exponentialcms_client.models.editorial_content_result import EditorialContentResult

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialContentResult from a JSON string
editorial_content_result_instance = EditorialContentResult.from_json(json)
# print the JSON string representation of the object
print(EditorialContentResult.to_json())

# convert the object into a dict
editorial_content_result_dict = editorial_content_result_instance.to_dict()
# create an instance of EditorialContentResult from a dict
editorial_content_result_from_dict = EditorialContentResult.from_dict(editorial_content_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


