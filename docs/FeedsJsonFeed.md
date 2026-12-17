# FeedsJsonFeed

JSON Feed 1.1.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **str** |  | 
**title** | **str** |  | 
**home_page_url** | **str** |  | 
**feed_url** | **str** |  | 
**description** | **str** |  | 
**items** | [**List[FeedsItem]**](FeedsItem.md) |  | 

## Example

```python
from exponentialcms_client.models.feeds_json_feed import FeedsJsonFeed

# TODO update the JSON string below
json = "{}"
# create an instance of FeedsJsonFeed from a JSON string
feeds_json_feed_instance = FeedsJsonFeed.from_json(json)
# print the JSON string representation of the object
print(FeedsJsonFeed.to_json())

# convert the object into a dict
feeds_json_feed_dict = feeds_json_feed_instance.to_dict()
# create an instance of FeedsJsonFeed from a dict
feeds_json_feed_from_dict = FeedsJsonFeed.from_dict(feeds_json_feed_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


