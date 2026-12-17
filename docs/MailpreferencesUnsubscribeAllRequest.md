# MailpreferencesUnsubscribeAllRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token** | **str** | The token of a link from a mail, for a person who is not signed in. | [optional] 

## Example

```python
from exponentialcms_client.models.mailpreferences_unsubscribe_all_request import MailpreferencesUnsubscribeAllRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MailpreferencesUnsubscribeAllRequest from a JSON string
mailpreferences_unsubscribe_all_request_instance = MailpreferencesUnsubscribeAllRequest.from_json(json)
# print the JSON string representation of the object
print(MailpreferencesUnsubscribeAllRequest.to_json())

# convert the object into a dict
mailpreferences_unsubscribe_all_request_dict = mailpreferences_unsubscribe_all_request_instance.to_dict()
# create an instance of MailpreferencesUnsubscribeAllRequest from a dict
mailpreferences_unsubscribe_all_request_from_dict = MailpreferencesUnsubscribeAllRequest.from_dict(mailpreferences_unsubscribe_all_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


