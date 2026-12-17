# AuditChain


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**channel** | **str** |  | 
**result** | **str** | ok, broken or unchecked (from the last exp:audit verify). | 
**files** | **int** |  | 
**first_break** | **str** |  | 
**verified_at** | **str** |  | 
**partial** | **bool** |  | 

## Example

```python
from exponentialcms_client.models.audit_chain import AuditChain

# TODO update the JSON string below
json = "{}"
# create an instance of AuditChain from a JSON string
audit_chain_instance = AuditChain.from_json(json)
# print the JSON string representation of the object
print(AuditChain.to_json())

# convert the object into a dict
audit_chain_dict = audit_chain_instance.to_dict()
# create an instance of AuditChain from a dict
audit_chain_from_dict = AuditChain.from_dict(audit_chain_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


