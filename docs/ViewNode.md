# ViewNode


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**content_id** | **int** |  | 
**remote_id** | **str** |  | 
**name** | **str** |  | 
**class_identifier** | **str** |  | 
**parent_node_id** | **int** |  | 
**depth** | **int** |  | 
**url_alias** | **str** | The address of the location inside the siteaccess (leading slash). | 
**language_code** | **str** |  | 
**main_node_id** | **int** |  | 
**modified** | **str** | ISO 8601. | 

## Example

```python
from exponentialcms_client.models.view_node import ViewNode

# TODO update the JSON string below
json = "{}"
# create an instance of ViewNode from a JSON string
view_node_instance = ViewNode.from_json(json)
# print the JSON string representation of the object
print(ViewNode.to_json())

# convert the object into a dict
view_node_dict = view_node_instance.to_dict()
# create an instance of ViewNode from a dict
view_node_from_dict = ViewNode.from_dict(view_node_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


