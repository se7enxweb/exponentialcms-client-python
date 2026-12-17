# ViewResolution


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** | The address asked for, normalized, without its view parameters; for nodeId the address of the location. | 
**kind** | **str** |  | 
**status** | **int** | The HTTP status the site answers: 200, 301, 302, 303, 307, 308, 403 or 404. | 
**location** | **str** | redirect: the target, an address of the site (leading slash, with the view parameters) or a full URL. | 
**siteaccess** | **str** | The siteaccess the answer was made in (its aliases, override.ini and designs). | 
**node** | [**ViewNode**](ViewNode.md) |  | 
**view_mode** | **str** |  | 
**override** | [**ViewOverride**](ViewOverride.md) |  | 
**template** | [**ViewTemplate**](ViewTemplate.md) |  | 
**view_parameters** | [**Dict[str, ViewResolutionViewParametersValue]**](ViewResolutionViewParametersValue.md) | The view parameters of the address, /(offset)/10 as {\&quot;offset\&quot;:10}. | 
**kernel_error** | **int** | The kernel error the site shows for the address (eZError kernel numbers), so a front end can draw the same error page: 1 access denied (forbidden), 3 not available (no such location), 20 module not found (nothing at the address; the site names the first part of the address). Null for content, redirects, modules, and the notFound answers the site does not show as one of these (a hidden location, a class the contract does not show). | [optional] 

## Example

```python
from exponentialcms_client.models.view_resolution import ViewResolution

# TODO update the JSON string below
json = "{}"
# create an instance of ViewResolution from a JSON string
view_resolution_instance = ViewResolution.from_json(json)
# print the JSON string representation of the object
print(ViewResolution.to_json())

# convert the object into a dict
view_resolution_dict = view_resolution_instance.to_dict()
# create an instance of ViewResolution from a dict
view_resolution_from_dict = ViewResolution.from_dict(view_resolution_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


