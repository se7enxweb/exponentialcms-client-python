# EventsKinds


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[EventsKind]**](EventsKind.md) |  | 
**journal** | **bool** | The journal is written here (the GraphQL API is on and somebody listens). | 

## Example

```python
from exponentialcms_client.models.events_kinds import EventsKinds

# TODO update the JSON string below
json = "{}"
# create an instance of EventsKinds from a JSON string
events_kinds_instance = EventsKinds.from_json(json)
# print the JSON string representation of the object
print(EventsKinds.to_json())

# convert the object into a dict
events_kinds_dict = events_kinds_instance.to_dict()
# create an instance of EventsKinds from a dict
events_kinds_from_dict = EventsKinds.from_dict(events_kinds_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


