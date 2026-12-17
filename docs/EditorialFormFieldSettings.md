# EditorialFormFieldSettings

The class attribute's settings: dataInt1-4, dataFloat1-4, dataText1-5 (eztext: dataInt1 rows; ezimage: dataInt1 the largest file in MB).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data_int1** | **int** |  | [optional] 
**data_int2** | **int** |  | [optional] 
**data_int3** | **int** |  | [optional] 
**data_int4** | **int** |  | [optional] 
**data_float1** | **float** |  | [optional] 
**data_float2** | **float** |  | [optional] 
**data_float3** | **float** |  | [optional] 
**data_float4** | **float** |  | [optional] 
**data_text1** | **str** |  | [optional] 
**data_text2** | **str** |  | [optional] 
**data_text3** | **str** |  | [optional] 
**data_text4** | **str** |  | [optional] 
**data_text5** | **str** |  | [optional] 

## Example

```python
from exponentialcms_client.models.editorial_form_field_settings import EditorialFormFieldSettings

# TODO update the JSON string below
json = "{}"
# create an instance of EditorialFormFieldSettings from a JSON string
editorial_form_field_settings_instance = EditorialFormFieldSettings.from_json(json)
# print the JSON string representation of the object
print(EditorialFormFieldSettings.to_json())

# convert the object into a dict
editorial_form_field_settings_dict = editorial_form_field_settings_instance.to_dict()
# create an instance of EditorialFormFieldSettings from a dict
editorial_form_field_settings_from_dict = EditorialFormFieldSettings.from_dict(editorial_form_field_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


