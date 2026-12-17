# MailpreferencesLink


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | The same for every address: nobody learns whether one is known. | 

## Example

```python
from exponentialcms_client.models.mailpreferences_link import MailpreferencesLink

# TODO update the JSON string below
json = "{}"
# create an instance of MailpreferencesLink from a JSON string
mailpreferences_link_instance = MailpreferencesLink.from_json(json)
# print the JSON string representation of the object
print(MailpreferencesLink.to_json())

# convert the object into a dict
mailpreferences_link_dict = mailpreferences_link_instance.to_dict()
# create an instance of MailpreferencesLink from a dict
mailpreferences_link_from_dict = MailpreferencesLink.from_dict(mailpreferences_link_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


