# EditorialFormCategories

content.ini [ClassAttributeSettings]: the default category and the name of each category.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**default** | **str** |  | 
**names** | [**List[EditorialFormCategoriesNamesInner]**](EditorialFormCategoriesNamesInner.md) |  | 

## Example

```python
from exponentialcms_client.models.editorial_form_categories import EditorialFormCategories

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialFormCategories from a JSON string
editorial_form_categories_instance = EditorialFormCategories.from_json(json)
# print the JSON string representation of the object
print(EditorialFormCategories.to_json())

# convert the object into a dict
editorial_form_categories_dict = editorial_form_categories_instance.to_dict()
# create an instance of EditorialFormCategories from a dict
editorial_form_categories_from_dict = EditorialFormCategories.from_dict(editorial_form_categories_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


