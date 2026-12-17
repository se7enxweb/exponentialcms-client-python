# exponentialcms_client.AuditApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**audit_chains**](AuditApi.md#audit_chains) | **GET** /audit/chains | The state of the hash chain of each channel the requester may read.
[**audit_event**](AuditApi.md#audit_event) | **GET** /audit/events/{id} | One audit event.
[**audit_events**](AuditApi.md#audit_events) | **GET** /audit/events | Audit events, newest first, with the filters of the audit console.


# **audit_chains**
> AuditChains audit_chains(if_none_match=if_none_match)

The state of the hash chain of each channel the requester may read.

Optional: part of the feature set audit; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.audit_chains import AuditChains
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
    api_instance = exponentialcms_client.AuditApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The state of the hash chain of each channel the requester may read.
        api_response = api_instance.audit_chains(if_none_match=if_none_match)
        print("The response of AuditApi->audit_chains:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuditApi->audit_chains: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**AuditChains**](AuditChains.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The state of the hash chain of each channel the requester may read. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **audit_event**
> AuditEvent audit_event(id, if_none_match=if_none_match)

One audit event.

Optional: part of the feature set audit; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.audit_event import AuditEvent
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
    api_instance = exponentialcms_client.AuditApi(api_client)
    id = 'id_example' # str | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # One audit event.
        api_response = api_instance.audit_event(id, if_none_match=if_none_match)
        print("The response of AuditApi->audit_event:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuditApi->audit_event: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**AuditEvent**](AuditEvent.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One audit event. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **audit_events**
> AuditEvents audit_events(channel=channel, name=name, user=user, login=login, object=object, target=target, result=result, severity=severity, request=request, var_from=var_from, to=to, q=q, limit=limit, offset=offset, if_none_match=if_none_match)

Audit events, newest first, with the filters of the audit console.

Optional: part of the feature set audit; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.audit_events import AuditEvents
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
    api_instance = exponentialcms_client.AuditApi(api_client)
    channel = 'channel_example' # str |  (optional)
    name = 'name_example' # str |  (optional)
    user = 'user_example' # str |  (optional)
    login = 'login_example' # str |  (optional)
    object = 'object_example' # str |  (optional)
    target = 'target_example' # str |  (optional)
    result = 'result_example' # str |  (optional)
    severity = 'severity_example' # str |  (optional)
    request = 'request_example' # str |  (optional)
    var_from = 'var_from_example' # str |  (optional)
    to = 'to_example' # str |  (optional)
    q = 'q_example' # str |  (optional)
    limit = 50 # int |  (optional) (default to 50)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Audit events, newest first, with the filters of the audit console.
        api_response = api_instance.audit_events(channel=channel, name=name, user=user, login=login, object=object, target=target, result=result, severity=severity, request=request, var_from=var_from, to=to, q=q, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of AuditApi->audit_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuditApi->audit_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **channel** | **str**|  | [optional] 
 **name** | **str**|  | [optional] 
 **user** | **str**|  | [optional] 
 **login** | **str**|  | [optional] 
 **object** | **str**|  | [optional] 
 **target** | **str**|  | [optional] 
 **result** | **str**|  | [optional] 
 **severity** | **str**|  | [optional] 
 **request** | **str**|  | [optional] 
 **var_from** | **str**|  | [optional] 
 **to** | **str**|  | [optional] 
 **q** | **str**|  | [optional] 
 **limit** | **int**|  | [optional] [default to 50]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**AuditEvents**](AuditEvents.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Audit events, newest first, with the filters of the audit console. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

