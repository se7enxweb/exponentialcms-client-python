# WebhooksTestResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**endpoint** | **str** |  | 
**sent** | **bool** |  | 
**status** | **int** |  | 
**ms** | **int** |  | 
**error** | **str** |  | 

## Example

```python
from exponentialcms_client.models.webhooks_test_result import WebhooksTestResult

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksTestResult from a JSON string
webhooks_test_result_instance = WebhooksTestResult.from_json(json)
# print the JSON string representation of the object
print(WebhooksTestResult.to_json())

# convert the object into a dict
webhooks_test_result_dict = webhooks_test_result_instance.to_dict()
# create an instance of WebhooksTestResult from a dict
webhooks_test_result_from_dict = WebhooksTestResult.from_dict(webhooks_test_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


