# exponentialcms_client.MailpreferencesApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**mailpreferences_get**](MailpreferencesApi.md#mailpreferences_get) | **GET** /mailpreferences/preferences | The person&#39;s mail categories with their state and frequency.
[**mailpreferences_request_link**](MailpreferencesApi.md#mailpreferences_request_link) | **POST** /mailpreferences/link | Sends a link to the preferences to an address; the answer is the same for every address.
[**mailpreferences_set**](MailpreferencesApi.md#mailpreferences_set) | **POST** /mailpreferences/preferences | Switches categories on or off (double opt-in: pending until confirmed), sets frequencies, or switches all optional mail.
[**mailpreferences_unsubscribe_all**](MailpreferencesApi.md#mailpreferences_unsubscribe_all) | **POST** /mailpreferences/unsubscribe | No optional mail any more: the master switch off and the address on the suppression list.


# **mailpreferences_get**
> MailpreferencesPreferences mailpreferences_get(token=token, if_none_match=if_none_match)

The person's mail categories with their state and frequency.

Optional: part of the feature set mailpreferences; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.mailpreferences_preferences import MailpreferencesPreferences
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
    api_instance = exponentialcms_client.MailpreferencesApi(api_client)
    token = 'token_example' # str | The token of a link from a mail, for a person who is not signed in. (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The person's mail categories with their state and frequency.
        api_response = api_instance.mailpreferences_get(token=token, if_none_match=if_none_match)
        print("The response of MailpreferencesApi->mailpreferences_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MailpreferencesApi->mailpreferences_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token** | **str**| The token of a link from a mail, for a person who is not signed in. | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**MailpreferencesPreferences**](MailpreferencesPreferences.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The person&#39;s mail categories with their state and frequency. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **mailpreferences_request_link**
> MailpreferencesLink mailpreferences_request_link(mailpreferences_request_link_request)

Sends a link to the preferences to an address; the answer is the same for every address.

Optional: part of the feature set mailpreferences; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.mailpreferences_link import MailpreferencesLink
from exponentialcms_client.models.mailpreferences_request_link_request import MailpreferencesRequestLinkRequest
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
    api_instance = exponentialcms_client.MailpreferencesApi(api_client)
    mailpreferences_request_link_request = exponentialcms_client.MailpreferencesRequestLinkRequest() # MailpreferencesRequestLinkRequest | 

    try:
        # Sends a link to the preferences to an address; the answer is the same for every address.
        api_response = api_instance.mailpreferences_request_link(mailpreferences_request_link_request)
        print("The response of MailpreferencesApi->mailpreferences_request_link:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MailpreferencesApi->mailpreferences_request_link: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **mailpreferences_request_link_request** | [**MailpreferencesRequestLinkRequest**](MailpreferencesRequestLinkRequest.md)|  | 

### Return type

[**MailpreferencesLink**](MailpreferencesLink.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Sends a link to the preferences to an address; the answer is the same for every address. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **mailpreferences_set**
> MailpreferencesPreferences mailpreferences_set(mailpreferences_set_request=mailpreferences_set_request)

Switches categories on or off (double opt-in: pending until confirmed), sets frequencies, or switches all optional mail.

Optional: part of the feature set mailpreferences; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.mailpreferences_preferences import MailpreferencesPreferences
from exponentialcms_client.models.mailpreferences_set_request import MailpreferencesSetRequest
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
    api_instance = exponentialcms_client.MailpreferencesApi(api_client)
    mailpreferences_set_request = exponentialcms_client.MailpreferencesSetRequest() # MailpreferencesSetRequest |  (optional)

    try:
        # Switches categories on or off (double opt-in: pending until confirmed), sets frequencies, or switches all optional mail.
        api_response = api_instance.mailpreferences_set(mailpreferences_set_request=mailpreferences_set_request)
        print("The response of MailpreferencesApi->mailpreferences_set:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MailpreferencesApi->mailpreferences_set: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **mailpreferences_set_request** | [**MailpreferencesSetRequest**](MailpreferencesSetRequest.md)|  | [optional] 

### Return type

[**MailpreferencesPreferences**](MailpreferencesPreferences.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Switches categories on or off (double opt-in: pending until confirmed), sets frequencies, or switches all optional mail. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **mailpreferences_unsubscribe_all**
> MailpreferencesPreferences mailpreferences_unsubscribe_all(mailpreferences_unsubscribe_all_request=mailpreferences_unsubscribe_all_request)

No optional mail any more: the master switch off and the address on the suppression list.

Optional: part of the feature set mailpreferences; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.mailpreferences_preferences import MailpreferencesPreferences
from exponentialcms_client.models.mailpreferences_unsubscribe_all_request import MailpreferencesUnsubscribeAllRequest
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
    api_instance = exponentialcms_client.MailpreferencesApi(api_client)
    mailpreferences_unsubscribe_all_request = exponentialcms_client.MailpreferencesUnsubscribeAllRequest() # MailpreferencesUnsubscribeAllRequest |  (optional)

    try:
        # No optional mail any more: the master switch off and the address on the suppression list.
        api_response = api_instance.mailpreferences_unsubscribe_all(mailpreferences_unsubscribe_all_request=mailpreferences_unsubscribe_all_request)
        print("The response of MailpreferencesApi->mailpreferences_unsubscribe_all:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MailpreferencesApi->mailpreferences_unsubscribe_all: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **mailpreferences_unsubscribe_all_request** | [**MailpreferencesUnsubscribeAllRequest**](MailpreferencesUnsubscribeAllRequest.md)|  | [optional] 

### Return type

[**MailpreferencesPreferences**](MailpreferencesPreferences.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | No optional mail any more: the master switch off and the address on the suppression list. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

