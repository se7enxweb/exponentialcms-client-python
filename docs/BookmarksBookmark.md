# BookmarksBookmark


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**kind** | **str** | view: a system page of the administration. | 
**node_id** | **int** |  | 
**name** | **str** |  | 
**folder_id** | **int** | 0: the top level. | 
**readable** | **bool** | The user may read the node now. | 
**url** | **str** | The node&#39;s address from the root of the siteaccess. | 

## Example

```python
from exponentialcms_client.models.bookmarks_bookmark import BookmarksBookmark

# TODO update the JSON string below
json = "{}"
# create an instance of BookmarksBookmark from a JSON string
bookmarks_bookmark_instance = BookmarksBookmark.from_json(json)
# print the JSON string representation of the object
print(BookmarksBookmark.to_json())

# convert the object into a dict
bookmarks_bookmark_dict = bookmarks_bookmark_instance.to_dict()
# create an instance of BookmarksBookmark from a dict
bookmarks_bookmark_from_dict = BookmarksBookmark.from_dict(bookmarks_bookmark_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


