# AccessNode

What the requester may do with one node. A node the requester may not read, or that does not exist, answers read: false and every other member false or empty, so the two cannot be told apart.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** | The node asked for. | 
**read** | **bool** | Read it (content/read with its limitations). | 
**edit** | **bool** | Edit its content (content/edit). | 
**remove** | **bool** | Remove it (content/remove). | 
**hide** | **bool** | Hide and reveal it (content/hide). | 
**move** | **bool** | Move it away (content/move; where to is checked per target). | 
**add_location** | **bool** | Place its content at one more location. | 
**remove_location** | **bool** | Remove this location of its content. | 
**create** | **bool** | Create something below it: true exactly when createClasses is not empty. | 
**create_classes** | **List[str]** | The identifiers of the classes the requester may create below it (content/create with its class and parent class limitations); empty when none. | 
**edit_languages** | **List[str]** | The locales of the translations of its content the requester may edit (eng-GB ...). | 
**create_languages** | **List[str]** | The locales the requester may add a translation of its content in. | 
**diff** | **bool** | Compare the versions of its content (content/diff). | 

## Example

```python
from exponentialcms_client.models.access_node import AccessNode

# TODO update the JSON string below
json = "{}"
# create an instance of AccessNode from a JSON string
access_node_instance = AccessNode.from_json(json)
# print the JSON string representation of the object
print(AccessNode.to_json())

# convert the object into a dict
access_node_dict = access_node_instance.to_dict()
# create an instance of AccessNode from a dict
access_node_from_dict = AccessNode.from_dict(access_node_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


