# BookmarksBookmarks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**items** | [**List[BookmarksBookmark]**](BookmarksBookmark.md) |  | 

## Example

```python
from exponentialcms_client.models.bookmarks_bookmarks import BookmarksBookmarks

# TODO update the JSON string below
json = "{}"
# create an instance of BookmarksBookmarks from a JSON string
bookmarks_bookmarks_instance = BookmarksBookmarks.from_json(json)
# print the JSON string representation of the object
print(BookmarksBookmarks.to_json())

# convert the object into a dict
bookmarks_bookmarks_dict = bookmarks_bookmarks_instance.to_dict()
# create an instance of BookmarksBookmarks from a dict
bookmarks_bookmarks_from_dict = BookmarksBookmarks.from_dict(bookmarks_bookmarks_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


