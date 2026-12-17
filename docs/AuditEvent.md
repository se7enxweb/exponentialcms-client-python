# AuditEvent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**time** | **str** | ISO 8601 UTC with milliseconds. | 
**name** | **str** |  | 
**label** | **str** |  | 
**channel** | **str** |  | 
**severity** | **str** |  | 
**login** | **str** |  | 
**user_id** | **int** |  | 
**ip** | **str** | As recorded under the privacy rules (often truncated). | 
**object_type** | **str** |  | 
**object_id** | **str** |  | 
**target_type** | **str** |  | 
**target_id** | **str** |  | 
**result** | **str** |  | 
**reason** | **str** |  | 
**request** | **str** |  | 
**siteaccess** | **str** |  | 

## Example

```python
from exponentialcms_client.models.audit_event import AuditEvent

# TODO update the JSON string below
json = "{}"
# create an instance of AuditEvent from a JSON string
audit_event_instance = AuditEvent.from_json(json)
# print the JSON string representation of the object
print(AuditEvent.to_json())

# convert the object into a dict
audit_event_dict = audit_event_instance.to_dict()
# create an instance of AuditEvent from a dict
audit_event_from_dict = AuditEvent.from_dict(audit_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


