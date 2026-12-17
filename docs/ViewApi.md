# exponentialcms_client.ViewApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**view_resolve**](ViewApi.md#view_resolve) | **GET** /view/resolve | The view of an address or a location as the site renders it: the location, the view mode, the template override content/view picks, the view parameters; redirects and not found as seo.resolve.


# **view_resolve**
> ViewResolution view_resolve(path=path, node_id=node_id, view_mode=view_mode, query=query, if_none_match=if_none_match)

The view of an address or a location as the site renders it: the location, the view mode, the template override content/view picks, the view parameters; redirects and not found as seo.resolve.

Optional: part of the feature set view; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.view_resolution import ViewResolution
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
    api_instance = exponentialcms_client.ViewApi(api_client)
    path = 'path_example' # str | The path inside the siteaccess, with view parameters if any (/about/(offset)/10); / is the start page. (optional)
    node_id = 56 # int | A location instead of a path. (optional)
    view_mode = 'view_mode_example' # str | The view mode (full, line, embed ...); default full, or the mode a path content/view/<mode>/<id> names. (optional)
    query = 'query_example' # str | The query of the address, for redirects of old addresses with one. (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The view of an address or a location as the site renders it: the location, the view mode, the template override content/view picks, the view parameters; redirects and not found as seo.resolve.
        api_response = api_instance.view_resolve(path=path, node_id=node_id, view_mode=view_mode, query=query, if_none_match=if_none_match)
        print("The response of ViewApi->view_resolve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ViewApi->view_resolve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **path** | **str**| The path inside the siteaccess, with view parameters if any (/about/(offset)/10); / is the start page. | [optional] 
 **node_id** | **int**| A location instead of a path. | [optional] 
 **view_mode** | **str**| The view mode (full, line, embed ...); default full, or the mode a path content/view/&lt;mode&gt;/&lt;id&gt; names. | [optional] 
 **query** | **str**| The query of the address, for redirects of old addresses with one. | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**ViewResolution**](ViewResolution.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The view of an address or a location as the site renders it: the location, the view mode, the template override content/view picks, the view parameters; redirects and not found as seo.resolve. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

