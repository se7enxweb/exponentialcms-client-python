# WebhooksDeleted


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**deleted** | **bool** |  | 

## Example

```python
from exponentialcms_client.models.webhooks_deleted import WebhooksDeleted

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksDeleted from a JSON string
webhooks_deleted_instance = WebhooksDeleted.from_json(json)
# print the JSON string representation of the object
print(WebhooksDeleted.to_json())

# convert the object into a dict
webhooks_deleted_dict = webhooks_deleted_instance.to_dict()
# create an instance of WebhooksDeleted from a dict
webhooks_deleted_from_dict = WebhooksDeleted.from_dict(webhooks_deleted_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


