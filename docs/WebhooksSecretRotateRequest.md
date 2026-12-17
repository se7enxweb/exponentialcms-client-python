# WebhooksSecretRotateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**grace_seconds** | **int** | Seconds the old secret keeps signing beside the new one (at most 7 days); 0: it is gone at once. | [optional] [default to 0]

## Example

```python
from exponentialcms_client.models.webhooks_secret_rotate_request import WebhooksSecretRotateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksSecretRotateRequest from a JSON string
webhooks_secret_rotate_request_instance = WebhooksSecretRotateRequest.from_json(json)
# print the JSON string representation of the object
print(WebhooksSecretRotateRequest.to_json())

# convert the object into a dict
webhooks_secret_rotate_request_dict = webhooks_secret_rotate_request_instance.to_dict()
# create an instance of WebhooksSecretRotateRequest from a dict
webhooks_secret_rotate_request_from_dict = WebhooksSecretRotateRequest.from_dict(webhooks_secret_rotate_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


