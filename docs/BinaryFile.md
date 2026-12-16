# BinaryFile

A file field.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_name** | **str** |  | 
**mime_type** | **str** |  | 
**size** | **int** |  | 
**url** | **str** |  | 
**stored_name** | **str** | The name of the file in the storage. | 
**path** | **str** | The file in the storage, as a design links it (/var/site/storage/original/image/&lt;name&gt;). | 

## Example

```python
from exponentialcms_client.models.binary_file import BinaryFile

# TODO update the JSON string below
json = "{}"
# create an instance of BinaryFile from a JSON string
binary_file_instance = BinaryFile.from_json(json)
# print the JSON string representation of the object
print(BinaryFile.to_json())

# convert the object into a dict
binary_file_dict = binary_file_instance.to_dict()
# create an instance of BinaryFile from a dict
binary_file_from_dict = BinaryFile.from_dict(binary_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


