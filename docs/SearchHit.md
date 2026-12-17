# SearchHit


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**content_id** | **int** |  | 
**remote_id** | **str** |  | 
**name** | **str** |  | 
**class_identifier** | **str** |  | 
**section_id** | **int** |  | 
**url_alias** | **str** | The URL alias of the location, without a leading slash. | 
**published** | **str** | ISO 8601. | 
**modified** | **str** | ISO 8601. | 
**highlight** | **str** | The name as HTML: escaped, the words searched for in &lt;mark&gt;. | 
**snippet** | **str** | A passage of a text field as HTML (escaped, the words in &lt;mark&gt;); null when no text field holds them. | 

## Example

```python
from exponentialcms_client.models.search_hit import SearchHit

# TODO update the JSON string below
json = "{}"
# create an instance of SearchHit from a JSON string
search_hit_instance = SearchHit.from_json(json)
# print the JSON string representation of the object
print(SearchHit.to_json())

# convert the object into a dict
search_hit_dict = search_hit_instance.to_dict()
# create an instance of SearchHit from a dict
search_hit_from_dict = SearchHit.from_dict(search_hit_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


