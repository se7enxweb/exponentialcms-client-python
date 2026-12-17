# exponentialcms_client.NavigationApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**navigation_breadcrumb**](NavigationApi.md#navigation_breadcrumb) | **GET** /navigation/breadcrumb | The path from the site&#39;s root to a node, as the requester may read it.
[**navigation_menu**](NavigationApi.md#navigation_menu) | **GET** /navigation/menu | The menu below a node (the site&#39;s root by default), up to four levels, as the parent sorts its children.


# **navigation_breadcrumb**
> NavigationBreadcrumb navigation_breadcrumb(node_id, if_none_match=if_none_match)

The path from the site's root to a node, as the requester may read it.

Optional: part of the feature set navigation; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.navigation_breadcrumb import NavigationBreadcrumb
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
    api_instance = exponentialcms_client.NavigationApi(api_client)
    node_id = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The path from the site's root to a node, as the requester may read it.
        api_response = api_instance.navigation_breadcrumb(node_id, if_none_match=if_none_match)
        print("The response of NavigationApi->navigation_breadcrumb:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NavigationApi->navigation_breadcrumb: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**NavigationBreadcrumb**](NavigationBreadcrumb.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The path from the site&#39;s root to a node, as the requester may read it. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **navigation_menu**
> NavigationMenu navigation_menu(root_node_id=root_node_id, kind=kind, classes=classes, depth=depth, limit=limit, if_none_match=if_none_match)

The menu below a node (the site's root by default), up to four levels, as the parent sorts its children.

Optional: part of the feature set navigation; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.navigation_menu import NavigationMenu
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
    api_instance = exponentialcms_client.NavigationApi(api_client)
    root_node_id = 56 # int |  (optional)
    kind = top # str | top or left: the classes of menu.ini [MenuContentSettings]; all: every class. (optional) (default to top)
    classes = ['classes_example'] # List[str] | These classes instead of the kind's. (optional)
    depth = 1 # int |  (optional) (default to 1)
    limit = 50 # int | Children per level at most. (optional) (default to 50)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The menu below a node (the site's root by default), up to four levels, as the parent sorts its children.
        api_response = api_instance.navigation_menu(root_node_id=root_node_id, kind=kind, classes=classes, depth=depth, limit=limit, if_none_match=if_none_match)
        print("The response of NavigationApi->navigation_menu:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NavigationApi->navigation_menu: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **root_node_id** | **int**|  | [optional] 
 **kind** | **str**| top or left: the classes of menu.ini [MenuContentSettings]; all: every class. | [optional] [default to top]
 **classes** | [**List[str]**](str.md)| These classes instead of the kind&#39;s. | [optional] 
 **depth** | **int**|  | [optional] [default to 1]
 **limit** | **int**| Children per level at most. | [optional] [default to 50]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**NavigationMenu**](NavigationMenu.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The menu below a node (the site&#39;s root by default), up to four levels, as the parent sorts its children. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

