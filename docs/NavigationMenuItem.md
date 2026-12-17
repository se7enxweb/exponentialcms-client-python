# NavigationMenuItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**name** | **str** |  | 
**url** | **str** | The address of the node in this siteaccess, from the root (\&quot;/\&quot; for the root). | 
**class_identifier** | **str** |  | 
**has_children** | **bool** | It has menu children, also below the depth asked for. | 
**children** | [**List[NavigationMenuItem]**](NavigationMenuItem.md) |  | 

## Example

```python
from exponentialcms_client.models.navigation_menu_item import NavigationMenuItem

# TODO update the JSON string below
json = "{}"
# create an instance of NavigationMenuItem from a JSON string
navigation_menu_item_instance = NavigationMenuItem.from_json(json)
# print the JSON string representation of the object
print(NavigationMenuItem.to_json())

# convert the object into a dict
navigation_menu_item_dict = navigation_menu_item_instance.to_dict()
# create an instance of NavigationMenuItem from a dict
navigation_menu_item_from_dict = NavigationMenuItem.from_dict(navigation_menu_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


