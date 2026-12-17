# AccountDeletion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pending** | **bool** |  | 
**mode** | **str** | What happens when it is due: deactivate (an administrator can undo it) or remove (for good). | 
**requested** | **str** |  | 
**due** | **str** |  | 
**cooling_off_days** | **int** | Days between a request and its execution. | 

## Example

```python
from exponentialcms_client.models.account_deletion import AccountDeletion

# TODO update the JSON string below
json = "{}"
# create an instance of AccountDeletion from a JSON string
account_deletion_instance = AccountDeletion.from_json(json)
# print the JSON string representation of the object
print(AccountDeletion.to_json())

# convert the object into a dict
account_deletion_dict = account_deletion_instance.to_dict()
# create an instance of AccountDeletion from a dict
account_deletion_from_dict = AccountDeletion.from_dict(account_deletion_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


