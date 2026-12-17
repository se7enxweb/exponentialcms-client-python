# AnalyticsClassCount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**class_identifier** | **str** |  | 
**count** | **int** |  | 

## Example

```python
from exponentialcms_client.models.analytics_class_count import AnalyticsClassCount

# TODO update the JSON string below
json = "{}"
# create an instance of AnalyticsClassCount from a JSON string
analytics_class_count_instance = AnalyticsClassCount.from_json(json)
# print the JSON string representation of the object
print(AnalyticsClassCount.to_json())

# convert the object into a dict
analytics_class_count_dict = analytics_class_count_instance.to_dict()
# create an instance of AnalyticsClassCount from a dict
analytics_class_count_from_dict = AnalyticsClassCount.from_dict(analytics_class_count_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


