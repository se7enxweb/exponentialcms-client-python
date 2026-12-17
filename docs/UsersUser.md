# UsersUser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The content object id of the account. | 
**login** | **str** |  | 
**email** | **str** | Only for a requester who may assign roles (role/assign); null otherwise. | 
**name** | **str** |  | 
**states** | **List[str]** | The most pressing first; active when none applies. | 
**enabled** | **bool** |  | 
**unactivated** | **bool** | Disabled and still waiting for its activation. | 
**locked** | **bool** | More failed sign-ins than [UserSettings] MaxNumberOfFailedLogin allows. | 
**failed_login_attempts** | **int** |  | 
**login_count** | **int** |  | 
**last_login** | **datetime** | The last sign-in or the last request after a longer pause; null: never. | 
**idle_days** | **int** | Whole days since lastLogin; null: never. | 
**object** | **str** | The state of the account&#39;s content object. | 
**main_node_id** | **int** |  | 
**groups** | [**List[UsersGroupRef]**](UsersGroupRef.md) | The parents of its locations. | 
**roles** | **List[str]** | The names of the roles assigned to it or to a group above it. | 
**shared_login** | **int** | How many listed accounts have this login, in any case (1: only this one). | 
**shared_email** | **int** | How many listed accounts have this address (1: only this one); null without role/assign. | 
**max_login** | **int** | Simultaneous sign-ins allowed; null: no limit. | 
**created** | **datetime** |  | 
**modified** | **datetime** |  | 
**role_assignments** | [**List[UsersRoleAssignment]**](UsersRoleAssignment.md) |  | 
**fields** | [**List[UsersField]**](UsersField.md) |  | 

## Example

```python
from exponentialcms_client.models.users_user import UsersUser

# TODO update the JSON string below
json = "{}"
# create an instance of UsersUser from a JSON string
users_user_instance = UsersUser.from_json(json)
# print the JSON string representation of the object
print(UsersUser.to_json())

# convert the object into a dict
users_user_dict = users_user_instance.to_dict()
# create an instance of UsersUser from a dict
users_user_from_dict = UsersUser.from_dict(users_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


