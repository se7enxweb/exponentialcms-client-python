# AnalyticsDay


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **str** | YYYY-MM-DD (UTC). | 
**total** | **int** |  | 
**classes** | [**List[AnalyticsClassCount]**](AnalyticsClassCount.md) |  | 

## Example

```python
from exponentialcms_client.models.analytics_day import AnalyticsDay

# TODO update the JSON string below
json = "{}"
# create an instance of AnalyticsDay from a JSON string
analytics_day_instance = AnalyticsDay.from_json(json)
# print the JSON string representation of the object
print(AnalyticsDay.to_json())

# convert the object into a dict
analytics_day_dict = analytics_day_instance.to_dict()
# create an instance of AnalyticsDay from a dict
analytics_day_from_dict = AnalyticsDay.from_dict(analytics_day_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


