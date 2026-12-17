# AnalyticsViewCount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**node_id** | **int** |  | 
**content_id** | **int** |  | 
**name** | **str** |  | 
**class_identifier** | **str** |  | 
**url_alias** | **str** |  | 
**views** | **int** |  | 

## Example

```python
from exponentialcms_client.models.analytics_view_count import AnalyticsViewCount

# TODO update the JSON string below
json = "{}"
# create an instance of AnalyticsViewCount from a JSON string
analytics_view_count_instance = AnalyticsViewCount.from_json(json)
# print the JSON string representation of the object
print(AnalyticsViewCount.to_json())

# convert the object into a dict
analytics_view_count_dict = analytics_view_count_instance.to_dict()
# create an instance of AnalyticsViewCount from a dict
analytics_view_count_from_dict = AnalyticsViewCount.from_dict(analytics_view_count_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


