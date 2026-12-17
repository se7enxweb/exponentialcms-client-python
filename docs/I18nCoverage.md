# I18nCoverage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**subtree** | **int** |  | 
**total** | **int** | Published content items in the subtree. | 
**languages** | [**List[I18nCoverageEntry]**](I18nCoverageEntry.md) |  | 

## Example

```python
from exponentialcms_client.models.i18n_coverage import I18nCoverage

# TODO update the JSON string below
json = "{}"
# create an instance of I18nCoverage from a JSON string
i18n_coverage_instance = I18nCoverage.from_json(json)
# print the JSON string representation of the object
print(I18nCoverage.to_json())

# convert the object into a dict
i18n_coverage_dict = i18n_coverage_instance.to_dict()
# create an instance of I18nCoverage from a dict
i18n_coverage_from_dict = I18nCoverage.from_dict(i18n_coverage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


