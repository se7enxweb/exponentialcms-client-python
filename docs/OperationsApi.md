# exponentialcms_client.OperationsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**operations_get**](OperationsApi.md#operations_get) | **GET** /operations/{id} | One operation this request may call, with its input and output schema.
[**operations_list**](OperationsApi.md#operations_list) | **GET** /operations | The sets and operations of the contract this request may call.


# **operations_get**
> OperationsDetail operations_get(id, if_none_match=if_none_match)

One operation this request may call, with its input and output schema.

Optional: part of the feature set operations; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.operations_detail import OperationsDetail
from exponentialcms_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = exponentialcms_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: bearer
configuration = exponentialcms_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with exponentialcms_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = exponentialcms_client.OperationsApi(api_client)
    id = 'id_example' # str | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # One operation this request may call, with its input and output schema.
        api_response = api_instance.operations_get(id, if_none_match=if_none_match)
        print("The response of OperationsApi->operations_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OperationsApi->operations_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**OperationsDetail**](OperationsDetail.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One operation this request may call, with its input and output schema. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operations_list**
> OperationsList operations_list(set=set, if_none_match=if_none_match)

The sets and operations of the contract this request may call.

Optional: part of the feature set operations; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.operations_list import OperationsList
from exponentialcms_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = exponentialcms_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: bearer
configuration = exponentialcms_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with exponentialcms_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = exponentialcms_client.OperationsApi(api_client)
    set = 'set_example' # str | Only the operations of this set. (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The sets and operations of the contract this request may call.
        api_response = api_instance.operations_list(set=set, if_none_match=if_none_match)
        print("The response of OperationsApi->operations_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OperationsApi->operations_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set** | **str**| Only the operations of this set. | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**OperationsList**](OperationsList.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The sets and operations of the contract this request may call. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

