# I18nCoverageEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**locale** | **str** |  | 
**translated** | **int** |  | 
**percent** | **float** |  | 

## Example

```python
from exponentialcms_client.models.i18n_coverage_entry import I18nCoverageEntry

# TODO update the JSON string below
json = "{}"
# create an instance of I18nCoverageEntry from a JSON string
i18n_coverage_entry_instance = I18nCoverageEntry.from_json(json)
# print the JSON string representation of the object
print(I18nCoverageEntry.to_json())

# convert the object into a dict
i18n_coverage_entry_dict = i18n_coverage_entry_instance.to_dict()
# create an instance of I18nCoverageEntry from a dict
i18n_coverage_entry_from_dict = I18nCoverageEntry.from_dict(i18n_coverage_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


