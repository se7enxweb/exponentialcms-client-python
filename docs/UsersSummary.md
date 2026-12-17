# UsersSummary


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

## Example

```python
from exponentialcms_client.models.users_summary import UsersSummary

# TODO update the JSON string below
json = "{}"
# create an instance of UsersSummary from a JSON string
users_summary_instance = UsersSummary.from_json(json)
# print the JSON string representation of the object
print(UsersSummary.to_json())

# convert the object into a dict
users_summary_dict = users_summary_instance.to_dict()
# create an instance of UsersSummary from a dict
users_summary_from_dict = UsersSummary.from_dict(users_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


