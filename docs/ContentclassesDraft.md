# ContentclassesDraft

A class draft someone is editing in the class editor.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**modifier_id** | **int** |  | 
**modified** | **datetime** |  | 

## Example

```python
from exponentialcms_client.models.contentclasses_draft import ContentclassesDraft

# TODO update the JSON string below
json = "{}"
# create an instance of ContentclassesDraft from a JSON string
contentclasses_draft_instance = ContentclassesDraft.from_json(json)
# print the JSON string representation of the object
print(ContentclassesDraft.to_json())

# convert the object into a dict
contentclasses_draft_dict = contentclasses_draft_instance.to_dict()
# create an instance of ContentclassesDraft from a dict
contentclasses_draft_from_dict = ContentclassesDraft.from_dict(contentclasses_draft_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


