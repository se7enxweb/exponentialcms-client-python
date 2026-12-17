# exponentialcms_client.UrlaliasesApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**urlaliases_node**](UrlaliasesApi.md#urlaliases_node) | **GET** /urlaliases/nodes/{nodeId} | The addresses of a node: the generated one per language and its custom aliases, paged.
[**urlaliases_node_add**](UrlaliasesApi.md#urlaliases_node_add) | **POST** /urlaliases/nodes/{nodeId}/aliases | Adds a custom alias to a node, as the URL alias page does; the text is cleaned up the same way.
[**urlaliases_node_remove**](UrlaliasesApi.md#urlaliases_node_remove) | **DELETE** /urlaliases/nodes/{nodeId}/aliases/{key} | Removes one custom alias of a node.
[**urlaliases_wildcards**](UrlaliasesApi.md#urlaliases_wildcards) | **GET** /urlaliases/wildcards | The URL wildcards, by text and kind, as the wildcard page lists them.
[**urlaliases_wildcards_add**](UrlaliasesApi.md#urlaliases_wildcards_add) | **POST** /urlaliases/wildcards | Creates a wildcard, as the wildcard page does: every {n} of the destination needs its n-th * in the pattern.
[**urlaliases_wildcards_remove**](UrlaliasesApi.md#urlaliases_wildcards_remove) | **DELETE** /urlaliases/wildcards/{id} | Removes one wildcard.


# **urlaliases_node**
> UrlaliasesNode urlaliases_node(node_id, limit=limit, offset=offset, if_none_match=if_none_match)

The addresses of a node: the generated one per language and its custom aliases, paged.

Optional: part of the feature set urlaliases; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.urlaliases_node import UrlaliasesNode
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
    api_instance = exponentialcms_client.UrlaliasesApi(api_client)
    node_id = 56 # int | 
    limit = 25 # int |  (optional) (default to 25)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The addresses of a node: the generated one per language and its custom aliases, paged.
        api_response = api_instance.urlaliases_node(node_id, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of UrlaliasesApi->urlaliases_node:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UrlaliasesApi->urlaliases_node: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 
 **limit** | **int**|  | [optional] [default to 25]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**UrlaliasesNode**](UrlaliasesNode.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The addresses of a node: the generated one per language and its custom aliases, paged. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **urlaliases_node_add**
> UrlaliasesAdded urlaliases_node_add(node_id, urlaliases_node_add_request)

Adds a custom alias to a node, as the URL alias page does; the text is cleaned up the same way.

Optional: part of the feature set urlaliases; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.urlaliases_added import UrlaliasesAdded
from exponentialcms_client.models.urlaliases_node_add_request import UrlaliasesNodeAddRequest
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
    api_instance = exponentialcms_client.UrlaliasesApi(api_client)
    node_id = 56 # int | 
    urlaliases_node_add_request = exponentialcms_client.UrlaliasesNodeAddRequest() # UrlaliasesNodeAddRequest | 

    try:
        # Adds a custom alias to a node, as the URL alias page does; the text is cleaned up the same way.
        api_response = api_instance.urlaliases_node_add(node_id, urlaliases_node_add_request)
        print("The response of UrlaliasesApi->urlaliases_node_add:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UrlaliasesApi->urlaliases_node_add: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 
 **urlaliases_node_add_request** | [**UrlaliasesNodeAddRequest**](UrlaliasesNodeAddRequest.md)|  | 

### Return type

[**UrlaliasesAdded**](UrlaliasesAdded.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Adds a custom alias to a node, as the URL alias page does; the text is cleaned up the same way. |  * X-Exponential-Schema -  <br>  |
**400** | A problem: invalid_language, bad_request. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: alias_taken. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **urlaliases_node_remove**
> UrlaliasesRemoved urlaliases_node_remove(node_id, key)

Removes one custom alias of a node.

Optional: part of the feature set urlaliases; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.urlaliases_removed import UrlaliasesRemoved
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
    api_instance = exponentialcms_client.UrlaliasesApi(api_client)
    node_id = 56 # int | 
    key = 'key_example' # str | 

    try:
        # Removes one custom alias of a node.
        api_response = api_instance.urlaliases_node_remove(node_id, key)
        print("The response of UrlaliasesApi->urlaliases_node_remove:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UrlaliasesApi->urlaliases_node_remove: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 
 **key** | **str**|  | 

### Return type

[**UrlaliasesRemoved**](UrlaliasesRemoved.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Removes one custom alias of a node. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **urlaliases_wildcards**
> UrlaliasesWildcards urlaliases_wildcards(q=q, kind=kind, limit=limit, offset=offset, if_none_match=if_none_match)

The URL wildcards, by text and kind, as the wildcard page lists them.

Optional: part of the feature set urlaliases; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.urlaliases_wildcards import UrlaliasesWildcards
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
    api_instance = exponentialcms_client.UrlaliasesApi(api_client)
    q = 'q_example' # str | Text the pattern or the destination contains. (optional)
    kind = all # str |  (optional) (default to all)
    limit = 25 # int |  (optional) (default to 25)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The URL wildcards, by text and kind, as the wildcard page lists them.
        api_response = api_instance.urlaliases_wildcards(q=q, kind=kind, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of UrlaliasesApi->urlaliases_wildcards:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UrlaliasesApi->urlaliases_wildcards: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| Text the pattern or the destination contains. | [optional] 
 **kind** | **str**|  | [optional] [default to all]
 **limit** | **int**|  | [optional] [default to 25]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**UrlaliasesWildcards**](UrlaliasesWildcards.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The URL wildcards, by text and kind, as the wildcard page lists them. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **urlaliases_wildcards_add**
> UrlaliasesWildcard urlaliases_wildcards_add(urlaliases_wildcards_add_request)

Creates a wildcard, as the wildcard page does: every {n} of the destination needs its n-th * in the pattern.

Optional: part of the feature set urlaliases; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.urlaliases_wildcard import UrlaliasesWildcard
from exponentialcms_client.models.urlaliases_wildcards_add_request import UrlaliasesWildcardsAddRequest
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
    api_instance = exponentialcms_client.UrlaliasesApi(api_client)
    urlaliases_wildcards_add_request = exponentialcms_client.UrlaliasesWildcardsAddRequest() # UrlaliasesWildcardsAddRequest | 

    try:
        # Creates a wildcard, as the wildcard page does: every {n} of the destination needs its n-th * in the pattern.
        api_response = api_instance.urlaliases_wildcards_add(urlaliases_wildcards_add_request)
        print("The response of UrlaliasesApi->urlaliases_wildcards_add:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UrlaliasesApi->urlaliases_wildcards_add: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **urlaliases_wildcards_add_request** | [**UrlaliasesWildcardsAddRequest**](UrlaliasesWildcardsAddRequest.md)|  | 

### Return type

[**UrlaliasesWildcard**](UrlaliasesWildcard.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Creates a wildcard, as the wildcard page does: every {n} of the destination needs its n-th * in the pattern. |  * X-Exponential-Schema -  <br>  |
**400** | A problem: invalid_placeholder, bad_request. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**409** | A problem: wildcard_exists. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **urlaliases_wildcards_remove**
> UrlaliasesRemoved urlaliases_wildcards_remove(id)

Removes one wildcard.

Optional: part of the feature set urlaliases; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.urlaliases_removed import UrlaliasesRemoved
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
    api_instance = exponentialcms_client.UrlaliasesApi(api_client)
    id = 56 # int | 

    try:
        # Removes one wildcard.
        api_response = api_instance.urlaliases_wildcards_remove(id)
        print("The response of UrlaliasesApi->urlaliases_wildcards_remove:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UrlaliasesApi->urlaliases_wildcards_remove: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**UrlaliasesRemoved**](UrlaliasesRemoved.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Removes one wildcard. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

