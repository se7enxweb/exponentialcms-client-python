# AccessNode


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**read** | **bool** |  | 
**edit** | **bool** |  | 
**remove** | **bool** |  | 
**hide** | **bool** |  | 
**move** | **bool** | Move it away (where to is checked per target). | 
**add_location** | **bool** |  | 
**remove_location** | **bool** |  | 
**create** | **bool** | Create something below it. | 
**create_classes** | **List[str]** | The classes the requester may create below it (identifiers). | 
**edit_languages** | **List[str]** | The languages of the content the requester may edit (locales). | 
**create_languages** | **List[str]** | The languages the requester may add a translation in. | 
**diff** | **bool** | Compare its versions. | 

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


