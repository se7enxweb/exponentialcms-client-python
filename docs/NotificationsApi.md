# exponentialcms_client.NotificationsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**notifications_dismiss**](NotificationsApi.md#notifications_dismiss) | **DELETE** /notifications/notifications/{id} | Removes a notification of the requester.
[**notifications_get**](NotificationsApi.md#notifications_get) | **GET** /notifications/notifications/{id} | One notification of the requester.
[**notifications_list**](NotificationsApi.md#notifications_list) | **GET** /notifications/notifications | The requester&#39;s notifications, newest first.
[**notifications_mark_all_read**](NotificationsApi.md#notifications_mark_all_read) | **POST** /notifications/read-all | Marks every unread notification of the requester read, optionally of one type or source.
[**notifications_mark_read**](NotificationsApi.md#notifications_mark_read) | **POST** /notifications/notifications/{id}/read | Marks a notification read (or, with read false, unread again).
[**notifications_preferences**](NotificationsApi.md#notifications_preferences) | **GET** /notifications/preferences | The requester&#39;s own channels per notification type: which channels the site sends each type to and which are on.
[**notifications_preferences_set**](NotificationsApi.md#notifications_preferences_set) | **PUT** /notifications/preferences | Switches a channel of a notification type on or off for the requester&#39;s own account; never the system channel, never a channel the site does not send the type to.
[**notifications_types**](NotificationsApi.md#notifications_types) | **GET** /notifications/types | The notification types of the installation and the channels each goes to here.
[**notifications_unread_count**](NotificationsApi.md#notifications_unread_count) | **GET** /notifications/unread-count | How many notifications of the requester are unread.


# **notifications_dismiss**
> NotificationsChanged notifications_dismiss(id)

Removes a notification of the requester.

Optional: part of the feature set notifications; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.notifications_changed import NotificationsChanged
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
    api_instance = exponentialcms_client.NotificationsApi(api_client)
    id = 56 # int | 

    try:
        # Removes a notification of the requester.
        api_response = api_instance.notifications_dismiss(id)
        print("The response of NotificationsApi->notifications_dismiss:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotificationsApi->notifications_dismiss: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**NotificationsChanged**](NotificationsChanged.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Removes a notification of the requester. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **notifications_get**
> NotificationsNotification notifications_get(id, if_none_match=if_none_match)

One notification of the requester.

Optional: part of the feature set notifications; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.notifications_notification import NotificationsNotification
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
    api_instance = exponentialcms_client.NotificationsApi(api_client)
    id = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # One notification of the requester.
        api_response = api_instance.notifications_get(id, if_none_match=if_none_match)
        print("The response of NotificationsApi->notifications_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotificationsApi->notifications_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**NotificationsNotification**](NotificationsNotification.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One notification of the requester. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **notifications_list**
> NotificationsPage notifications_list(type=type, source=source, state=state, var_from=var_from, to=to, limit=limit, offset=offset, if_none_match=if_none_match)

The requester's notifications, newest first.

Optional: part of the feature set notifications; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.notifications_page import NotificationsPage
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
    api_instance = exponentialcms_client.NotificationsApi(api_client)
    type = 'type_example' # str | A notification type, <source>.<event> (search.saved_matched ...). (optional)
    source = 'source_example' # str |  (optional)
    state = all # str |  (optional) (default to all)
    var_from = 'var_from_example' # str | A day (YYYY-MM-DD), inclusive. (optional)
    to = 'to_example' # str | A day (YYYY-MM-DD), inclusive. (optional)
    limit = 20 # int |  (optional) (default to 20)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The requester's notifications, newest first.
        api_response = api_instance.notifications_list(type=type, source=source, state=state, var_from=var_from, to=to, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of NotificationsApi->notifications_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotificationsApi->notifications_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **type** | **str**| A notification type, &lt;source&gt;.&lt;event&gt; (search.saved_matched ...). | [optional] 
 **source** | **str**|  | [optional] 
 **state** | **str**|  | [optional] [default to all]
 **var_from** | **str**| A day (YYYY-MM-DD), inclusive. | [optional] 
 **to** | **str**| A day (YYYY-MM-DD), inclusive. | [optional] 
 **limit** | **int**|  | [optional] [default to 20]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**NotificationsPage**](NotificationsPage.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The requester&#39;s notifications, newest first. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **notifications_mark_all_read**
> NotificationsChanged notifications_mark_all_read(notifications_mark_all_read_request=notifications_mark_all_read_request)

Marks every unread notification of the requester read, optionally of one type or source.

Optional: part of the feature set notifications; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.notifications_changed import NotificationsChanged
from exponentialcms_client.models.notifications_mark_all_read_request import NotificationsMarkAllReadRequest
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
    api_instance = exponentialcms_client.NotificationsApi(api_client)
    notifications_mark_all_read_request = exponentialcms_client.NotificationsMarkAllReadRequest() # NotificationsMarkAllReadRequest |  (optional)

    try:
        # Marks every unread notification of the requester read, optionally of one type or source.
        api_response = api_instance.notifications_mark_all_read(notifications_mark_all_read_request=notifications_mark_all_read_request)
        print("The response of NotificationsApi->notifications_mark_all_read:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotificationsApi->notifications_mark_all_read: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **notifications_mark_all_read_request** | [**NotificationsMarkAllReadRequest**](NotificationsMarkAllReadRequest.md)|  | [optional] 

### Return type

[**NotificationsChanged**](NotificationsChanged.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Marks every unread notification of the requester read, optionally of one type or source. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **notifications_mark_read**
> NotificationsNotification notifications_mark_read(id, notifications_mark_read_request=notifications_mark_read_request)

Marks a notification read (or, with read false, unread again).

Optional: part of the feature set notifications; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.notifications_mark_read_request import NotificationsMarkReadRequest
from exponentialcms_client.models.notifications_notification import NotificationsNotification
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
    api_instance = exponentialcms_client.NotificationsApi(api_client)
    id = 56 # int | 
    notifications_mark_read_request = exponentialcms_client.NotificationsMarkReadRequest() # NotificationsMarkReadRequest |  (optional)

    try:
        # Marks a notification read (or, with read false, unread again).
        api_response = api_instance.notifications_mark_read(id, notifications_mark_read_request=notifications_mark_read_request)
        print("The response of NotificationsApi->notifications_mark_read:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotificationsApi->notifications_mark_read: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **notifications_mark_read_request** | [**NotificationsMarkReadRequest**](NotificationsMarkReadRequest.md)|  | [optional] 

### Return type

[**NotificationsNotification**](NotificationsNotification.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Marks a notification read (or, with read false, unread again). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **notifications_preferences**
> NotificationsPreferences notifications_preferences(if_none_match=if_none_match)

The requester's own channels per notification type: which channels the site sends each type to and which are on.

Optional: part of the feature set notifications; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.notifications_preferences import NotificationsPreferences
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
    api_instance = exponentialcms_client.NotificationsApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The requester's own channels per notification type: which channels the site sends each type to and which are on.
        api_response = api_instance.notifications_preferences(if_none_match=if_none_match)
        print("The response of NotificationsApi->notifications_preferences:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotificationsApi->notifications_preferences: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**NotificationsPreferences**](NotificationsPreferences.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The requester&#39;s own channels per notification type: which channels the site sends each type to and which are on. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: unauthorized. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **notifications_preferences_set**
> NotificationsTypePreference notifications_preferences_set(notifications_preferences_set_request)

Switches a channel of a notification type on or off for the requester's own account; never the system channel, never a channel the site does not send the type to.

Optional: part of the feature set notifications; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.notifications_preferences_set_request import NotificationsPreferencesSetRequest
from exponentialcms_client.models.notifications_type_preference import NotificationsTypePreference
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
    api_instance = exponentialcms_client.NotificationsApi(api_client)
    notifications_preferences_set_request = exponentialcms_client.NotificationsPreferencesSetRequest() # NotificationsPreferencesSetRequest | 

    try:
        # Switches a channel of a notification type on or off for the requester's own account; never the system channel, never a channel the site does not send the type to.
        api_response = api_instance.notifications_preferences_set(notifications_preferences_set_request)
        print("The response of NotificationsApi->notifications_preferences_set:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotificationsApi->notifications_preferences_set: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **notifications_preferences_set_request** | [**NotificationsPreferencesSetRequest**](NotificationsPreferencesSetRequest.md)|  | 

### Return type

[**NotificationsTypePreference**](NotificationsTypePreference.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Switches a channel of a notification type on or off for the requester&#39;s own account; never the system channel, never a channel the site does not send the type to. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: unauthorized. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: unknown_type, not_found. |  -  |
**409** | A problem: required_channel. |  -  |
**422** | A problem: not_a_channel, invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**500** | A problem: not_stored, internal, contract_violation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **notifications_types**
> NotificationsTypes notifications_types(if_none_match=if_none_match)

The notification types of the installation and the channels each goes to here.

Optional: part of the feature set notifications; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.notifications_types import NotificationsTypes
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
    api_instance = exponentialcms_client.NotificationsApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The notification types of the installation and the channels each goes to here.
        api_response = api_instance.notifications_types(if_none_match=if_none_match)
        print("The response of NotificationsApi->notifications_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotificationsApi->notifications_types: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**NotificationsTypes**](NotificationsTypes.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The notification types of the installation and the channels each goes to here. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **notifications_unread_count**
> NotificationsCount notifications_unread_count(if_none_match=if_none_match)

How many notifications of the requester are unread.

Optional: part of the feature set notifications; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.notifications_count import NotificationsCount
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
    api_instance = exponentialcms_client.NotificationsApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # How many notifications of the requester are unread.
        api_response = api_instance.notifications_unread_count(if_none_match=if_none_match)
        print("The response of NotificationsApi->notifications_unread_count:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotificationsApi->notifications_unread_count: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**NotificationsCount**](NotificationsCount.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | How many notifications of the requester are unread. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

