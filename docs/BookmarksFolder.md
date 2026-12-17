# BookmarksFolder


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**parent_id** | **int** |  | 

## Example

```python
from exponentialcms_client.models.bookmarks_folder import BookmarksFolder

# TODO update the JSON string below
json = "{}"
# create an instance of BookmarksFolder from a JSON string
bookmarks_folder_instance = BookmarksFolder.from_json(json)
# print the JSON string representation of the object
print(BookmarksFolder.to_json())

# convert the object into a dict
bookmarks_folder_dict = bookmarks_folder_instance.to_dict()
# create an instance of BookmarksFolder from a dict
bookmarks_folder_from_dict = BookmarksFolder.from_dict(bookmarks_folder_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


