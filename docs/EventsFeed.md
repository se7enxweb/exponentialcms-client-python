# EventsFeed


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**events** | [**List[EventsEvent]**](EventsEvent.md) |  | 
**position** | **str** | Where the next request starts (after&#x3D;). | 
**lost** | **bool** | The cursor was older than the journal files kept: events between were lost. | 
**more** | **bool** | More events wait after position: ask again at once. | 

## Example

```python
from exponentialcms_client.models.events_feed import EventsFeed

# TODO update the JSON string below
json = "{}"
# create an instance of EventsFeed from a JSON string
events_feed_instance = EventsFeed.from_json(json)
# print the JSON string representation of the object
print(EventsFeed.to_json())

# convert the object into a dict
events_feed_dict = events_feed_instance.to_dict()
# create an instance of EventsFeed from a dict
events_feed_from_dict = EventsFeed.from_dict(events_feed_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


