# SearchSavedAlert


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**enabled** | **bool** |  | 
**since** | **str** | ISO 8601: hits published after this are new. | 
**last_checked** | **str** | ISO 8601: the last run. | 
**last_notified** | **str** | ISO 8601: the last notice. | 

## Example

```python
from exponentialcms_client.models.search_saved_alert import SearchSavedAlert

# TODO update the JSON string below
json = "{}"
# create an instance of SearchSavedAlert from a JSON string
search_saved_alert_instance = SearchSavedAlert.from_json(json)
# print the JSON string representation of the object
print(SearchSavedAlert.to_json())

# convert the object into a dict
search_saved_alert_dict = search_saved_alert_instance.to_dict()
# create an instance of SearchSavedAlert from a dict
search_saved_alert_from_dict = SearchSavedAlert.from_dict(search_saved_alert_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


