# SearchSavedAlertSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** |  | 

## Example

```python
from exponentialcms_client.models.search_saved_alert_set_request import SearchSavedAlertSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SearchSavedAlertSetRequest from a JSON string
search_saved_alert_set_request_instance = SearchSavedAlertSetRequest.from_json(json)
# print the JSON string representation of the object
print(SearchSavedAlertSetRequest.to_json())

# convert the object into a dict
search_saved_alert_set_request_dict = search_saved_alert_set_request_instance.to_dict()
# create an instance of SearchSavedAlertSetRequest from a dict
search_saved_alert_set_request_from_dict = SearchSavedAlertSetRequest.from_dict(search_saved_alert_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


