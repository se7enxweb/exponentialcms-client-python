# exponentialcms_client.FormsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**forms_definition**](FormsApi.md#forms_definition) | **GET** /forms/forms/{nodeId} | The fields of a form, its rules (anonymous, unique) and the JSON Schema of a submission.
[**forms_submissions**](FormsApi.md#forms_submissions) | **GET** /forms/forms/{nodeId}/submissions | The submissions of a form, newest first.
[**forms_submit**](FormsApi.md#forms_submit) | **POST** /forms/forms/{nodeId}/submissions | Submit a form as the form view does: its rules, the datatypes&#39; validation, the collector&#39;s mail.


# **forms_definition**
> FormsDefinition forms_definition(node_id, if_none_match=if_none_match)

The fields of a form, its rules (anonymous, unique) and the JSON Schema of a submission.

Optional: part of the feature set forms; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.forms_definition import FormsDefinition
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
    api_instance = exponentialcms_client.FormsApi(api_client)
    node_id = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The fields of a form, its rules (anonymous, unique) and the JSON Schema of a submission.
        api_response = api_instance.forms_definition(node_id, if_none_match=if_none_match)
        print("The response of FormsApi->forms_definition:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FormsApi->forms_definition: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**FormsDefinition**](FormsDefinition.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The fields of a form, its rules (anonymous, unique) and the JSON Schema of a submission. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **forms_submissions**
> FormsSubmissions forms_submissions(node_id, limit=limit, offset=offset, if_none_match=if_none_match)

The submissions of a form, newest first.

Optional: part of the feature set forms; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.forms_submissions import FormsSubmissions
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
    api_instance = exponentialcms_client.FormsApi(api_client)
    node_id = 56 # int | 
    limit = 25 # int |  (optional) (default to 25)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The submissions of a form, newest first.
        api_response = api_instance.forms_submissions(node_id, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of FormsApi->forms_submissions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FormsApi->forms_submissions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 
 **limit** | **int**|  | [optional] [default to 25]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**FormsSubmissions**](FormsSubmissions.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The submissions of a form, newest first. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **forms_submit**
> FormsSubmitted forms_submit(node_id, forms_submit_request)

Submit a form as the form view does: its rules, the datatypes' validation, the collector's mail.

Optional: part of the feature set forms; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.forms_submit_request import FormsSubmitRequest
from exponentialcms_client.models.forms_submitted import FormsSubmitted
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
    api_instance = exponentialcms_client.FormsApi(api_client)
    node_id = 56 # int | 
    forms_submit_request = exponentialcms_client.FormsSubmitRequest() # FormsSubmitRequest | 

    try:
        # Submit a form as the form view does: its rules, the datatypes' validation, the collector's mail.
        api_response = api_instance.forms_submit(node_id, forms_submit_request)
        print("The response of FormsApi->forms_submit:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FormsApi->forms_submit: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 
 **forms_submit_request** | [**FormsSubmitRequest**](FormsSubmitRequest.md)|  | 

### Return type

[**FormsSubmitted**](FormsSubmitted.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Submit a form as the form view does: its rules, the datatypes&#39; validation, the collector&#39;s mail. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: unauthorized. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: already_submitted, not_api_submittable. |  -  |
**422** | A problem: invalid, unknown_field. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

