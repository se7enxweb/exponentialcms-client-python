# EventsEvent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**position** | **str** | The cursor after this event. | 
**id** | **str** |  | 
**event** | **str** |  | 
**time** | **str** |  | 
**object_id** | **int** |  | 
**remote_id** | **str** |  | 
**version** | **int** |  | 
**class_identifier** | **str** |  | 
**name** | **str** |  | 
**language** | **str** |  | 
**languages** | **List[str]** |  | 
**node_ids** | **List[int]** |  | 
**main_node_id** | **int** |  | 
**parent_node_ids** | **List[int]** |  | 
**old_parent_node_id** | **int** |  | 
**new_parent_node_id** | **int** |  | 
**mutation** | **str** |  | 
**migration** | **str** | The migration that made the change. | 
**object_ids** | **List[int]** | The objects of a migration&#39;s summary event. | 
**purge_tags** | **List[str]** | The cache tags the event may have made stale. | 
**data** | **object** | The declared fields of an event of a package kind, or of a cache clear. | [optional] 

## Example

```python
from exponentialcms_client.models.events_event import EventsEvent

# TODO update the JSON string below
json = "{}"
# create an instance of EventsEvent from a JSON string
events_event_instance = EventsEvent.from_json(json)
# print the JSON string representation of the object
print(EventsEvent.to_json())

# convert the object into a dict
events_event_dict = events_event_instance.to_dict()
# create an instance of EventsEvent from a dict
events_event_from_dict = EventsEvent.from_dict(events_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


