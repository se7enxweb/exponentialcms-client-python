# LinksList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | 
**offset** | **int** |  | 
**limit** | **int** |  | 
**items** | [**List[LinksLink]**](LinksLink.md) |  | 

## Example

```python
from exponentialcms_client.models.links_list import LinksList

# TODO update the JSON string below
json = "{}"
# create an instance of LinksList from a JSON string
links_list_instance = LinksList.from_json(json)
# print the JSON string representation of the object
print(LinksList.to_json())

# convert the object into a dict
links_list_dict = links_list_instance.to_dict()
# create an instance of LinksList from a dict
links_list_from_dict = LinksList.from_dict(links_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


