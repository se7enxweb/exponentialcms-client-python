# NavigationMenu


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**root_node_id** | **int** |  | 
**items** | [**List[NavigationMenuItem]**](NavigationMenuItem.md) |  | 

## Example

```python
from exponentialcms_client.models.navigation_menu import NavigationMenu

# TODO update the JSON string below
json = "{}"
# create an instance of NavigationMenu from a JSON string
navigation_menu_instance = NavigationMenu.from_json(json)
# print the JSON string representation of the object
print(NavigationMenu.to_json())

# convert the object into a dict
navigation_menu_dict = navigation_menu_instance.to_dict()
# create an instance of NavigationMenu from a dict
navigation_menu_from_dict = NavigationMenu.from_dict(navigation_menu_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


