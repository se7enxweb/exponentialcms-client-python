# AnalyticsPopular


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**subtree** | **int** |  | 
**items** | [**List[AnalyticsViewCount]**](AnalyticsViewCount.md) |  | 

## Example

```python
from exponentialcms_client.models.analytics_popular import AnalyticsPopular

# TODO update the JSON string below
json = "{}"
# create an instance of AnalyticsPopular from a JSON string
analytics_popular_instance = AnalyticsPopular.from_json(json)
# print the JSON string representation of the object
print(AnalyticsPopular.to_json())

# convert the object into a dict
analytics_popular_dict = analytics_popular_instance.to_dict()
# create an instance of AnalyticsPopular from a dict
analytics_popular_from_dict = AnalyticsPopular.from_dict(analytics_popular_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


