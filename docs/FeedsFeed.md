# FeedsFeed


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The access URL part: rss/feed/&lt;name&gt;. | 
**title** | **str** |  | 
**description** | **str** |  | 
**format** | **str** | The format of the public address: 1.0, 2.0, ATOM, ITUNES or OPML. | 
**url** | **str** | The public address of the feed in its own format. | 

## Example

```python
from exponentialcms_client.models.feeds_feed import FeedsFeed

# TODO update the JSON string below
json = "{}"
# create an instance of FeedsFeed from a JSON string
feeds_feed_instance = FeedsFeed.from_json(json)
# print the JSON string representation of the object
print(FeedsFeed.to_json())

# convert the object into a dict
feeds_feed_dict = feeds_feed_instance.to_dict()
# create an instance of FeedsFeed from a dict
feeds_feed_from_dict = FeedsFeed.from_dict(feeds_feed_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


