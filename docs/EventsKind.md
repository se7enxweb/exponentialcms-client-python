# EventsKind


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **str** |  | 
**origin** | **str** | content: sent without asking; explicit and package: only when asked for by name. | 
**description** | **str** |  | 

## Example

```python
from exponentialcms_client.models.events_kind import EventsKind

# TODO update the JSON string below
json = "{}"
# create an instance of EventsKind from a JSON string
events_kind_instance = EventsKind.from_json(json)
# print the JSON string representation of the object
print(EventsKind.to_json())

# convert the object into a dict
events_kind_dict = events_kind_instance.to_dict()
# create an instance of EventsKind from a dict
events_kind_from_dict = EventsKind.from_dict(events_kind_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


