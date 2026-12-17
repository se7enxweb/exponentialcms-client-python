# BookmarksFolders


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[BookmarksFolder]**](BookmarksFolder.md) |  | 

## Example

```python
from exponentialcms_client.models.bookmarks_folders import BookmarksFolders

# TODO update the JSON string below
json = "{}"
# create an instance of BookmarksFolders from a JSON string
bookmarks_folders_instance = BookmarksFolders.from_json(json)
# print the JSON string representation of the object
print(BookmarksFolders.to_json())

# convert the object into a dict
bookmarks_folders_dict = bookmarks_folders_instance.to_dict()
# create an instance of BookmarksFolders from a dict
bookmarks_folders_from_dict = BookmarksFolders.from_dict(bookmarks_folders_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


