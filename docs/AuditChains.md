# AuditChains


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[AuditChain]**](AuditChain.md) |  | 

## Example

```python
from exponentialcms_client.models.audit_chains import AuditChains

# TODO update the JSON string below
json = "{}"
# create an instance of AuditChains from a JSON string
audit_chains_instance = AuditChains.from_json(json)
# print the JSON string representation of the object
print(AuditChains.to_json())

# convert the object into a dict
audit_chains_dict = audit_chains_instance.to_dict()
# create an instance of AuditChains from a dict
audit_chains_from_dict = AuditChains.from_dict(audit_chains_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


