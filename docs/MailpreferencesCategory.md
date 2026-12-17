# MailpreferencesCategory


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | 
**name** | **str** |  | 
**description** | **str** |  | 
**essential** | **bool** | Always on (security, orders ...). | 
**state** | **str** | pending: a double opt-in waits for its confirmation mail. | 
**frequency** | **str** |  | 
**frequencies** | **List[str]** |  | 
**double_opt_in** | **bool** |  | 

## Example

```python
from exponentialcms_client.models.mailpreferences_category import MailpreferencesCategory

# TODO update the JSON string below
json = "{}"
# create an instance of MailpreferencesCategory from a JSON string
mailpreferences_category_instance = MailpreferencesCategory.from_json(json)
# print the JSON string representation of the object
print(MailpreferencesCategory.to_json())

# convert the object into a dict
mailpreferences_category_dict = mailpreferences_category_instance.to_dict()
# create an instance of MailpreferencesCategory from a dict
mailpreferences_category_from_dict = MailpreferencesCategory.from_dict(mailpreferences_category_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


