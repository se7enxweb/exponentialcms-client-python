# MailpreferencesSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token** | **str** | The token of a link from a mail, for a person who is not signed in. | [optional] 
**master** | **bool** | Optional mail at all (the categories keep their state). | [optional] 
**categories** | **object** | Category identifier &#x3D;&gt; true (on) or false (off). | [optional] 
**frequencies** | **object** | Category identifier &#x3D;&gt; immediate, daily or weekly. | [optional] 

## Example

```python
from exponentialcms_client.models.mailpreferences_set_request import MailpreferencesSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MailpreferencesSetRequest from a JSON string
mailpreferences_set_request_instance = MailpreferencesSetRequest.from_json(json)
# print the JSON string representation of the object
print(MailpreferencesSetRequest.to_json())

# convert the object into a dict
mailpreferences_set_request_dict = mailpreferences_set_request_instance.to_dict()
# create an instance of MailpreferencesSetRequest from a dict
mailpreferences_set_request_from_dict = MailpreferencesSetRequest.from_dict(mailpreferences_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


