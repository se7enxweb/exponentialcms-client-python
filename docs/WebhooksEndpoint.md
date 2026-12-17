# WebhooksEndpoint


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**url** | **str** | Scheme, host and path; the query and user part are not shown. | 
**events** | **List[str]** |  | 
**site_accesses** | **List[str]** |  | 
**classes** | **List[str]** |  | 
**subtrees** | **List[int]** |  | 
**payload** | **str** |  | 
**delivery** | **str** |  | 
**enabled** | **bool** |  | 
**secret_set** | **bool** | The signing secret is stored (Setup &gt; Secrets); never the secret. | 
**problem** | **str** | Why the end point gets nothing; null when it works. | 
**warnings** | **List[str]** |  | 
**waiting** | **int** |  | 
**failed** | **int** |  | 
**last_result** | **str** |  | 
**last_time** | **str** |  | 
**source** | **str** | ini: set in graphql.ini; table: kept in the database (exp_webhook_endpoint). | 
**read_only** | **bool** | An end point of graphql.ini: webhooks.update and webhooks.delete refuse it (ini_endpoint); exp:graphql:webhooks --import moves it into the table. | 

## Example

```python
from exponentialcms_client.models.webhooks_endpoint import WebhooksEndpoint

# TODO update the JSON string below
json = "{}"
# create an instance of WebhooksEndpoint from a JSON string
webhooks_endpoint_instance = WebhooksEndpoint.from_json(json)
# print the JSON string representation of the object
print(WebhooksEndpoint.to_json())

# convert the object into a dict
webhooks_endpoint_dict = webhooks_endpoint_instance.to_dict()
# create an instance of WebhooksEndpoint from a dict
webhooks_endpoint_from_dict = WebhooksEndpoint.from_dict(webhooks_endpoint_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


