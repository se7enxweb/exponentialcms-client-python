# BookmarksAddRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**folder_id** | **int** |  | [optional] [default to 0]

## Example

```python
from exponentialcms_client.models.bookmarks_add_request import BookmarksAddRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BookmarksAddRequest from a JSON string
bookmarks_add_request_instance = BookmarksAddRequest.from_json(json)
# print the JSON string representation of the object
print(BookmarksAddRequest.to_json())

# convert the object into a dict
bookmarks_add_request_dict = bookmarks_add_request_instance.to_dict()
# create an instance of BookmarksAddRequest from a dict
bookmarks_add_request_from_dict = BookmarksAddRequest.from_dict(bookmarks_add_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


