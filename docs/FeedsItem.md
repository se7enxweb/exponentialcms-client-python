# FeedsItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**url** | **str** |  | 
**title** | **str** |  | 
**content_html** | **str** | The item&#39;s text as the feed carries it. | 
**summary** | **str** |  | 
**date_published** | **str** |  | 
**date_modified** | **str** |  | 
**authors** | [**List[FeedsAuthor]**](FeedsAuthor.md) |  | 

## Example

```python
from exponentialcms_client.models.feeds_item import FeedsItem

# TODO update the JSON string below
json = "{}"
# create an instance of FeedsItem from a JSON string
feeds_item_instance = FeedsItem.from_json(json)
# print the JSON string representation of the object
print(FeedsItem.to_json())

# convert the object into a dict
feeds_item_dict = feeds_item_instance.to_dict()
# create an instance of FeedsItem from a dict
feeds_item_from_dict = FeedsItem.from_dict(feeds_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


