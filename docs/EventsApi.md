# exponentialcms_client.EventsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**events_feed**](EventsApi.md#events_feed) | **GET** /events/feed | The events after a cursor that the requester may read, oldest first; without after: none, and the position of the end.
[**events_kinds**](EventsApi.md#events_kinds) | **GET** /events/kinds | The event kinds this requester may receive: the content kinds, the explicit ones and the kinds of packages.


# **events_feed**
> EventsFeed events_feed(after=after, events=events, classes=classes, subtree_id=subtree_id, limit=limit, if_none_match=if_none_match)

The events after a cursor that the requester may read, oldest first; without after: none, and the position of the end.

Optional: part of the feature set events; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.events_feed import EventsFeed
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
    api_instance = exponentialcms_client.EventsApi(api_client)
    after = 'after_example' # str | The position of an earlier answer. (optional)
    events = ['events_example'] # List[str] | The kinds; none: the content kinds. Explicit and package kinds only by name. (optional)
    classes = ['classes_example'] # List[str] |  (optional)
    subtree_id = 56 # int | Only content at or below this node. (optional)
    limit = 50 # int |  (optional) (default to 50)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The events after a cursor that the requester may read, oldest first; without after: none, and the position of the end.
        api_response = api_instance.events_feed(after=after, events=events, classes=classes, subtree_id=subtree_id, limit=limit, if_none_match=if_none_match)
        print("The response of EventsApi->events_feed:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->events_feed: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **after** | **str**| The position of an earlier answer. | [optional] 
 **events** | [**List[str]**](str.md)| The kinds; none: the content kinds. Explicit and package kinds only by name. | [optional] 
 **classes** | [**List[str]**](str.md)|  | [optional] 
 **subtree_id** | **int**| Only content at or below this node. | [optional] 
 **limit** | **int**|  | [optional] [default to 50]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EventsFeed**](EventsFeed.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The events after a cursor that the requester may read, oldest first; without after: none, and the position of the end. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **events_kinds**
> EventsKinds events_kinds(if_none_match=if_none_match)

The event kinds this requester may receive: the content kinds, the explicit ones and the kinds of packages.

Optional: part of the feature set events; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.events_kinds import EventsKinds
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
    api_instance = exponentialcms_client.EventsApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The event kinds this requester may receive: the content kinds, the explicit ones and the kinds of packages.
        api_response = api_instance.events_kinds(if_none_match=if_none_match)
        print("The response of EventsApi->events_kinds:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->events_kinds: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EventsKinds**](EventsKinds.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The event kinds this requester may receive: the content kinds, the explicit ones and the kinds of packages. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

