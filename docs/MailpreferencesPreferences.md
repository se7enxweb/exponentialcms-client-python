# MailpreferencesPreferences


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The address, masked. | 
**account** | **bool** | The address belongs to a user account. | 
**master** | **bool** | Optional mail at all. | 
**suppressed** | **bool** | The address is on the suppression list: no optional mail. | 
**categories** | [**List[MailpreferencesCategory]**](MailpreferencesCategory.md) |  | 
**changes** | **object** | After a change: category &#x3D;&gt; on, off or pending_confirmation. | 

## Example

```python
from exponentialcms_client.models.mailpreferences_preferences import MailpreferencesPreferences

# TODO update the JSON string below
json = "{}"
# create an instance of MailpreferencesPreferences from a JSON string
mailpreferences_preferences_instance = MailpreferencesPreferences.from_json(json)
# print the JSON string representation of the object
print(MailpreferencesPreferences.to_json())

# convert the object into a dict
mailpreferences_preferences_dict = mailpreferences_preferences_instance.to_dict()
# create an instance of MailpreferencesPreferences from a dict
mailpreferences_preferences_from_dict = MailpreferencesPreferences.from_dict(mailpreferences_preferences_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


