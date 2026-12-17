# FeedsFeeds


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[FeedsFeed]**](FeedsFeed.md) |  | 

## Example

```python
from exponentialcms_client.models.feeds_feeds import FeedsFeeds

# TODO update the JSON string below
json = "{}"
# create an instance of FeedsFeeds from a JSON string
feeds_feeds_instance = FeedsFeeds.from_json(json)
# print the JSON string representation of the object
print(FeedsFeeds.to_json())

# convert the object into a dict
feeds_feeds_dict = feeds_feeds_instance.to_dict()
# create an instance of FeedsFeeds from a dict
feeds_feeds_from_dict = FeedsFeeds.from_dict(feeds_feeds_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


