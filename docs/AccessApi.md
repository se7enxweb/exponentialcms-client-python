# exponentialcms_client.AccessApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**access_capabilities**](AccessApi.md#access_capabilities) | **GET** /access/capabilities | What the requester may do with each node: read, edit, remove, hide, move, locations, create (which classes), translate (which languages).
[**access_check**](AccessApi.md#access_check) | **GET** /access/check | Whether the requester holds module functions (content/create, shop/buy ...): yes, limited or no.


# **access_capabilities**
> AccessCapabilities access_capabilities(node_ids, if_none_match=if_none_match)

What the requester may do with each node: read, edit, remove, hide, move, locations, create (which classes), translate (which languages).

Optional: part of the feature set access; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.access_capabilities import AccessCapabilities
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
    api_instance = exponentialcms_client.AccessApi(api_client)
    node_ids = [56] # List[int] | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # What the requester may do with each node: read, edit, remove, hide, move, locations, create (which classes), translate (which languages).
        api_response = api_instance.access_capabilities(node_ids, if_none_match=if_none_match)
        print("The response of AccessApi->access_capabilities:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccessApi->access_capabilities: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_ids** | [**List[int]**](int.md)|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**AccessCapabilities**](AccessCapabilities.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | What the requester may do with each node: read, edit, remove, hide, move, locations, create (which classes), translate (which languages). |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **access_check**
> AccessChecks access_check(functions, if_none_match=if_none_match)

Whether the requester holds module functions (content/create, shop/buy ...): yes, limited or no.

Optional: part of the feature set access; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.access_checks import AccessChecks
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
    api_instance = exponentialcms_client.AccessApi(api_client)
    functions = ['functions_example'] # List[str] | module/function pairs.
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Whether the requester holds module functions (content/create, shop/buy ...): yes, limited or no.
        api_response = api_instance.access_check(functions, if_none_match=if_none_match)
        print("The response of AccessApi->access_check:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccessApi->access_check: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **functions** | [**List[str]**](str.md)| module/function pairs. | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**AccessChecks**](AccessChecks.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Whether the requester holds module functions (content/create, shop/buy ...): yes, limited or no. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

