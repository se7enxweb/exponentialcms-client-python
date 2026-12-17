# BulkContentJobType


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**parameters** | **str** | The parameters the type takes. | 

## Example

```python
from exponentialcms_client.models.bulk_content_job_type import BulkContentJobType

# TODO update the JSON string below
json = "{}"
# create an instance of BulkContentJobType from a JSON string
bulk_content_job_type_instance = BulkContentJobType.from_json(json)
# print the JSON string representation of the object
print(BulkContentJobType.to_json())

# convert the object into a dict
bulk_content_job_type_dict = bulk_content_job_type_instance.to_dict()
# create an instance of BulkContentJobType from a dict
bulk_content_job_type_from_dict = BulkContentJobType.from_dict(bulk_content_job_type_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


