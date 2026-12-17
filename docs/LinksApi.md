# exponentialcms_client.LinksApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**links_get**](LinksApi.md#links_get) | **GET** /links/{id} | One link and the content that uses it.
[**links_list**](LinksApi.md#links_list) | **GET** /links | The external links of published content, by state and text.
[**links_set_valid**](LinksApi.md#links_set_valid) | **PATCH** /links/{id} | Marks a link valid or invalid, as \&quot;Set valid\&quot; and \&quot;Set invalid\&quot; of the URL management do.


# **links_get**
> LinksDetail links_get(id, if_none_match=if_none_match)

One link and the content that uses it.

Optional: part of the feature set links; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.links_detail import LinksDetail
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
    api_instance = exponentialcms_client.LinksApi(api_client)
    id = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # One link and the content that uses it.
        api_response = api_instance.links_get(id, if_none_match=if_none_match)
        print("The response of LinksApi->links_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LinksApi->links_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**LinksDetail**](LinksDetail.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One link and the content that uses it. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **links_list**
> LinksList links_list(valid=valid, checked=checked, q=q, sort=sort, limit=limit, offset=offset, if_none_match=if_none_match)

The external links of published content, by state and text.

Optional: part of the feature set links; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.links_list import LinksList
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
    api_instance = exponentialcms_client.LinksApi(api_client)
    valid = True # bool | true: only valid links; false: only broken ones. (optional)
    checked = 'checked_example' # str | never: links the link check has not seen yet. (optional)
    q = 'q_example' # str | Text the address contains (any case). (optional)
    sort = address # str |  (optional) (default to address)
    limit = 50 # int |  (optional) (default to 50)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The external links of published content, by state and text.
        api_response = api_instance.links_list(valid=valid, checked=checked, q=q, sort=sort, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of LinksApi->links_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LinksApi->links_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **valid** | **bool**| true: only valid links; false: only broken ones. | [optional] 
 **checked** | **str**| never: links the link check has not seen yet. | [optional] 
 **q** | **str**| Text the address contains (any case). | [optional] 
 **sort** | **str**|  | [optional] [default to address]
 **limit** | **int**|  | [optional] [default to 50]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**LinksList**](LinksList.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The external links of published content, by state and text. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A problem: bad_request. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **links_set_valid**
> LinksLink links_set_valid(id, links_set_valid_request)

Marks a link valid or invalid, as \"Set valid\" and \"Set invalid\" of the URL management do.

Optional: part of the feature set links; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.links_link import LinksLink
from exponentialcms_client.models.links_set_valid_request import LinksSetValidRequest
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
    api_instance = exponentialcms_client.LinksApi(api_client)
    id = 56 # int | 
    links_set_valid_request = exponentialcms_client.LinksSetValidRequest() # LinksSetValidRequest | 

    try:
        # Marks a link valid or invalid, as \"Set valid\" and \"Set invalid\" of the URL management do.
        api_response = api_instance.links_set_valid(id, links_set_valid_request)
        print("The response of LinksApi->links_set_valid:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LinksApi->links_set_valid: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **links_set_valid_request** | [**LinksSetValidRequest**](LinksSetValidRequest.md)|  | 

### Return type

[**LinksLink**](LinksLink.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Marks a link valid or invalid, as \&quot;Set valid\&quot; and \&quot;Set invalid\&quot; of the URL management do. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

