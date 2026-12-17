# WebhooksSecret


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**secret** | **str** | The new signing secret, shown this once and never again. | 
**grace_until** | **str** | ISO 8601: until then every delivery is signed with the old secret too (two sha256&#x3D; values); null: the old secret is gone now. | 

## Example

```python
from exponentialcms_client.models.webhooks_secret import WebhooksSecret

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksSecret from a JSON string
webhooks_secret_instance = WebhooksSecret.from_json(json)
# print the JSON string representation of the object
print(WebhooksSecret.to_json())

# convert the object into a dict
webhooks_secret_dict = webhooks_secret_instance.to_dict()
# create an instance of WebhooksSecret from a dict
webhooks_secret_from_dict = WebhooksSecret.from_dict(webhooks_secret_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


