# EditorialDraftsPublishRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expected_version** | **int** | The version that was published when the draft was read (the content&#39;s currentVersion). | [optional] 

## Example

```python
from exponentialcms_client.models.editorial_drafts_publish_request import EditorialDraftsPublishRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialDraftsPublishRequest from a JSON string
editorial_drafts_publish_request_instance = EditorialDraftsPublishRequest.from_json(json)
# print the JSON string representation of the object
print(EditorialDraftsPublishRequest.to_json())

# convert the object into a dict
editorial_drafts_publish_request_dict = editorial_drafts_publish_request_instance.to_dict()
# create an instance of EditorialDraftsPublishRequest from a dict
editorial_drafts_publish_request_from_dict = EditorialDraftsPublishRequest.from_dict(editorial_drafts_publish_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


