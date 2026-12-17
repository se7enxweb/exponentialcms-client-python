# AnalyticsPublishing


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** |  | 
**to** | **str** |  | 
**total** | **int** |  | 
**days** | [**List[AnalyticsDay]**](AnalyticsDay.md) | Every day of the period, also those without publishing. | 

## Example

```python
from exponentialcms_client.models.analytics_publishing import AnalyticsPublishing

# TODO update the JSON string below
json = "{}"
# create an instance of AnalyticsPublishing from a JSON string
analytics_publishing_instance = AnalyticsPublishing.from_json(json)
# print the JSON string representation of the object
print(AnalyticsPublishing.to_json())

# convert the object into a dict
analytics_publishing_dict = analytics_publishing_instance.to_dict()
# create an instance of AnalyticsPublishing from a dict
analytics_publishing_from_dict = AnalyticsPublishing.from_dict(analytics_publishing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


