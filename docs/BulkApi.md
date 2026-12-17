# exponentialcms_client.BulkApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**bulk_content_job_types**](BulkApi.md#bulk_content_job_types) | **GET** /bulk/content-job-types | The content job types the API may start, with their parameters.
[**bulk_content_jobs_cancel**](BulkApi.md#bulk_content_jobs_cancel) | **POST** /bulk/content-jobs/{id}/cancel | Cancels a content job: a queued or failed one at once, a running one after its current batch.
[**bulk_content_jobs_download**](BulkApi.md#bulk_content_jobs_download) | **GET** /bulk/content-jobs/{id}/download | A short-lived signed address of the file of a finished export (contentexport), for its owner or content/jobs.
[**bulk_content_jobs_get**](BulkApi.md#bulk_content_jobs_get) | **GET** /bulk/content-jobs/{id} | One content job with its progress and result.
[**bulk_content_jobs_list**](BulkApi.md#bulk_content_jobs_list) | **GET** /bulk/content-jobs | Content jobs, newest first: the requester&#39;s own, or everybody&#39;s with content/jobs.
[**bulk_content_jobs_start**](BulkApi.md#bulk_content_jobs_start) | **POST** /bulk/content-jobs | Plans a content job (dryRun: nodes, locks, nothing written) or creates it and starts its worker.


# **bulk_content_job_types**
> BulkContentJobTypes bulk_content_job_types(if_none_match=if_none_match)

The content job types the API may start, with their parameters.

Optional: part of the feature set bulk; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.bulk_content_job_types import BulkContentJobTypes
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
    api_instance = exponentialcms_client.BulkApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The content job types the API may start, with their parameters.
        api_response = api_instance.bulk_content_job_types(if_none_match=if_none_match)
        print("The response of BulkApi->bulk_content_job_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BulkApi->bulk_content_job_types: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**BulkContentJobTypes**](BulkContentJobTypes.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The content job types the API may start, with their parameters. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **bulk_content_jobs_cancel**
> BulkContentJob bulk_content_jobs_cancel(id)

Cancels a content job: a queued or failed one at once, a running one after its current batch.

Optional: part of the feature set bulk; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.bulk_content_job import BulkContentJob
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
    api_instance = exponentialcms_client.BulkApi(api_client)
    id = 'id_example' # str | 

    try:
        # Cancels a content job: a queued or failed one at once, a running one after its current batch.
        api_response = api_instance.bulk_content_jobs_cancel(id)
        print("The response of BulkApi->bulk_content_jobs_cancel:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BulkApi->bulk_content_jobs_cancel: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**BulkContentJob**](BulkContentJob.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Cancels a content job: a queued or failed one at once, a running one after its current batch. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **bulk_content_jobs_download**
> BulkContentJobDownload bulk_content_jobs_download(id, if_none_match=if_none_match)

A short-lived signed address of the file of a finished export (contentexport), for its owner or content/jobs.

Optional: part of the feature set bulk; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.bulk_content_job_download import BulkContentJobDownload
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
    api_instance = exponentialcms_client.BulkApi(api_client)
    id = 'id_example' # str | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # A short-lived signed address of the file of a finished export (contentexport), for its owner or content/jobs.
        api_response = api_instance.bulk_content_jobs_download(id, if_none_match=if_none_match)
        print("The response of BulkApi->bulk_content_jobs_download:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BulkApi->bulk_content_jobs_download: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**BulkContentJobDownload**](BulkContentJobDownload.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A short-lived signed address of the file of a finished export (contentexport), for its owner or content/jobs. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **bulk_content_jobs_get**
> BulkContentJob bulk_content_jobs_get(id, if_none_match=if_none_match)

One content job with its progress and result.

Optional: part of the feature set bulk; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.bulk_content_job import BulkContentJob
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
    api_instance = exponentialcms_client.BulkApi(api_client)
    id = 'id_example' # str | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # One content job with its progress and result.
        api_response = api_instance.bulk_content_jobs_get(id, if_none_match=if_none_match)
        print("The response of BulkApi->bulk_content_jobs_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BulkApi->bulk_content_jobs_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**BulkContentJob**](BulkContentJob.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One content job with its progress and result. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **bulk_content_jobs_list**
> BulkContentJobPage bulk_content_jobs_list(state=state, all=all, limit=limit, offset=offset, if_none_match=if_none_match)

Content jobs, newest first: the requester's own, or everybody's with content/jobs.

Optional: part of the feature set bulk; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.bulk_content_job_page import BulkContentJobPage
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
    api_instance = exponentialcms_client.BulkApi(api_client)
    state = all # str |  (optional) (default to all)
    all = False # bool | Everybody's jobs (content/jobs). (optional) (default to False)
    limit = 20 # int |  (optional) (default to 20)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Content jobs, newest first: the requester's own, or everybody's with content/jobs.
        api_response = api_instance.bulk_content_jobs_list(state=state, all=all, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of BulkApi->bulk_content_jobs_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BulkApi->bulk_content_jobs_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **state** | **str**|  | [optional] [default to all]
 **all** | **bool**| Everybody&#39;s jobs (content/jobs). | [optional] [default to False]
 **limit** | **int**|  | [optional] [default to 20]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**BulkContentJobPage**](BulkContentJobPage.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Content jobs, newest first: the requester&#39;s own, or everybody&#39;s with content/jobs. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **bulk_content_jobs_start**
> BulkContentJobStart bulk_content_jobs_start(bulk_content_jobs_start_request)

Plans a content job (dryRun: nodes, locks, nothing written) or creates it and starts its worker.

Optional: part of the feature set bulk; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.bulk_content_job_start import BulkContentJobStart
from exponentialcms_client.models.bulk_content_jobs_start_request import BulkContentJobsStartRequest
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
    api_instance = exponentialcms_client.BulkApi(api_client)
    bulk_content_jobs_start_request = exponentialcms_client.BulkContentJobsStartRequest() # BulkContentJobsStartRequest | 

    try:
        # Plans a content job (dryRun: nodes, locks, nothing written) or creates it and starts its worker.
        api_response = api_instance.bulk_content_jobs_start(bulk_content_jobs_start_request)
        print("The response of BulkApi->bulk_content_jobs_start:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BulkApi->bulk_content_jobs_start: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **bulk_content_jobs_start_request** | [**BulkContentJobsStartRequest**](BulkContentJobsStartRequest.md)|  | 

### Return type

[**BulkContentJobStart**](BulkContentJobStart.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Plans a content job (dryRun: nodes, locks, nothing written) or creates it and starts its worker. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

