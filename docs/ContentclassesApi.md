# exponentialcms_client.ContentclassesApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**contentclasses_datatypes**](ContentclassesApi.md#contentclasses_datatypes) | **GET** /contentclasses/datatypes | The datatypes a class attribute can have here (content.ini AvailableDataTypes[]), with what each supports and how often it is used.
[**contentclasses_get**](ContentclassesApi.md#contentclasses_get) | **GET** /contentclasses/{id} | One class with its patterns, default sort, translations, groups, a draft in the class editor and every attribute definition.
[**contentclasses_groups**](ContentclassesApi.md#contentclasses_groups) | **GET** /contentclasses/groups | The class groups by name, with how many classes each has.
[**contentclasses_list**](ContentclassesApi.md#contentclasses_list) | **GET** /contentclasses | The defined content classes by name: ids, groups, object counts, whether the content API serves them.


# **contentclasses_datatypes**
> ContentclassesDatatypes contentclasses_datatypes(if_none_match=if_none_match)

The datatypes a class attribute can have here (content.ini AvailableDataTypes[]), with what each supports and how often it is used.

Optional: part of the feature set contentclasses; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.contentclasses_datatypes import ContentclassesDatatypes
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
    api_instance = exponentialcms_client.ContentclassesApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The datatypes a class attribute can have here (content.ini AvailableDataTypes[]), with what each supports and how often it is used.
        api_response = api_instance.contentclasses_datatypes(if_none_match=if_none_match)
        print("The response of ContentclassesApi->contentclasses_datatypes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentclassesApi->contentclasses_datatypes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**ContentclassesDatatypes**](ContentclassesDatatypes.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The datatypes a class attribute can have here (content.ini AvailableDataTypes[]), with what each supports and how often it is used. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **contentclasses_get**
> ContentclassesClass contentclasses_get(id, if_none_match=if_none_match)

One class with its patterns, default sort, translations, groups, a draft in the class editor and every attribute definition.

Optional: part of the feature set contentclasses; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.contentclasses_class import ContentclassesClass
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
    api_instance = exponentialcms_client.ContentclassesApi(api_client)
    id = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # One class with its patterns, default sort, translations, groups, a draft in the class editor and every attribute definition.
        api_response = api_instance.contentclasses_get(id, if_none_match=if_none_match)
        print("The response of ContentclassesApi->contentclasses_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentclassesApi->contentclasses_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**ContentclassesClass**](ContentclassesClass.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One class with its patterns, default sort, translations, groups, a draft in the class editor and every attribute definition. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **contentclasses_groups**
> ContentclassesGroups contentclasses_groups(if_none_match=if_none_match)

The class groups by name, with how many classes each has.

Optional: part of the feature set contentclasses; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.contentclasses_groups import ContentclassesGroups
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
    api_instance = exponentialcms_client.ContentclassesApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The class groups by name, with how many classes each has.
        api_response = api_instance.contentclasses_groups(if_none_match=if_none_match)
        print("The response of ContentclassesApi->contentclasses_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentclassesApi->contentclasses_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**ContentclassesGroups**](ContentclassesGroups.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The class groups by name, with how many classes each has. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **contentclasses_list**
> ContentclassesList contentclasses_list(group_id=group_id, q=q, remote_id=remote_id, container=container, if_none_match=if_none_match)

The defined content classes by name: ids, groups, object counts, whether the content API serves them.

Optional: part of the feature set contentclasses; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.contentclasses_list import ContentclassesList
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
    api_instance = exponentialcms_client.ContentclassesApi(api_client)
    group_id = 56 # int | Only the classes of this group. (optional)
    q = 'q_example' # str | Text the name or identifier contains. (optional)
    remote_id = 'remote_id_example' # str | Only the class with this remote id. (optional)
    container = True # bool | Only containers (true) or only the others (false). (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The defined content classes by name: ids, groups, object counts, whether the content API serves them.
        api_response = api_instance.contentclasses_list(group_id=group_id, q=q, remote_id=remote_id, container=container, if_none_match=if_none_match)
        print("The response of ContentclassesApi->contentclasses_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentclassesApi->contentclasses_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **int**| Only the classes of this group. | [optional] 
 **q** | **str**| Text the name or identifier contains. | [optional] 
 **remote_id** | **str**| Only the class with this remote id. | [optional] 
 **container** | **bool**| Only containers (true) or only the others (false). | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**ContentclassesList**](ContentclassesList.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The defined content classes by name: ids, groups, object counts, whether the content API serves them. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

