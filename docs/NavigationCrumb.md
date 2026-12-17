# NavigationCrumb


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**name** | **str** |  | 
**url** | **str** | The address of the node in this siteaccess, from the root (\&quot;/\&quot; for the root). | 
**class_identifier** | **str** |  | 

## Example

```python
from exponentialcms_client.models.navigation_crumb import NavigationCrumb

# TODO update the JSON string below
json = "{}"
# create an instance of NavigationCrumb from a JSON string
navigation_crumb_instance = NavigationCrumb.from_json(json)
# print the JSON string representation of the object
print(NavigationCrumb.to_json())

# convert the object into a dict
navigation_crumb_dict = navigation_crumb_instance.to_dict()
# create an instance of NavigationCrumb from a dict
navigation_crumb_from_dict = NavigationCrumb.from_dict(navigation_crumb_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


