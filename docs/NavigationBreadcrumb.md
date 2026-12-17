# NavigationBreadcrumb


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[NavigationCrumb]**](NavigationCrumb.md) | From the root to the node. | 

## Example

```python
from exponentialcms_client.models.navigation_breadcrumb import NavigationBreadcrumb

# TODO update the JSON string below
json = "{}"
# create an instance of NavigationBreadcrumb from a JSON string
navigation_breadcrumb_instance = NavigationBreadcrumb.from_json(json)
# print the JSON string representation of the object
print(NavigationBreadcrumb.to_json())

# convert the object into a dict
navigation_breadcrumb_dict = navigation_breadcrumb_instance.to_dict()
# create an instance of NavigationBreadcrumb from a dict
navigation_breadcrumb_from_dict = NavigationBreadcrumb.from_dict(navigation_breadcrumb_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


