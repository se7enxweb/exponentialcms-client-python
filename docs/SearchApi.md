# exponentialcms_client.SearchApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**search_page**](SearchApi.md#search_page) | **GET** /search/page | The site&#39;s search page (content/search) as its template sees it: the search of view parameters, the filter bar (content types, sort orders), the active filters, \&quot;Did you mean\&quot;, the page of hits and the pager&#39;s numbers, from the same engine and settings.
[**search_query**](SearchApi.md#search_query) | **GET** /search/query | Search: hits with highlights, filters, sort and facets.
[**search_saved_alert_get**](SearchApi.md#search_saved_alert_get) | **GET** /search/saved/{id}/alert | Whether a saved search of the requester has an alert, and when it last ran and told.
[**search_saved_alert_set**](SearchApi.md#search_saved_alert_set) | **PUT** /search/saved/{id}/alert | Switches the alert of a saved search on or off: a user notification when new hits are published (cronjob searchalerts.php, at most AlertNotificationsPerDay a day).
[**search_saved_create**](SearchApi.md#search_saved_create) | **POST** /search/saved | Saves a search (text, section, subtree) under a name; the same search again keeps one entry and takes the new name.
[**search_saved_delete**](SearchApi.md#search_saved_delete) | **DELETE** /search/saved/{id} | Removes a saved search of the requester.
[**search_saved_list**](SearchApi.md#search_saved_list) | **GET** /search/saved | The requester&#39;s saved searches.
[**search_saved_run**](SearchApi.md#search_saved_run) | **GET** /search/saved/{id}/run | Runs a saved search: the hits as search.query answers them.
[**search_similar**](SearchApi.md#search_similar) | **GET** /search/similar | Similar content: the telling words of a location the requester may read, searched again; hits by read rights, never the location itself.
[**search_spell**](SearchApi.md#search_spell) | **GET** /search/spell | Spelling: the text as the engine&#39;s spell checker corrects it (ezfind); the kernel&#39;s engine has none and answers supported false.
[**search_suggest**](SearchApi.md#search_suggest) | **GET** /search/suggest | Type-ahead: titles of content and phrases others searched for that start like the text.
[**search_top**](SearchApi.md#search_top) | **GET** /search/top | The phrases searched for most, with how many hits they got on average.


# **search_page**
> SearchPage search_page(path=path, if_none_match=if_none_match)

The site's search page (content/search) as its template sees it: the search of view parameters, the filter bar (content types, sort orders), the active filters, \"Did you mean\", the page of hits and the pager's numbers, from the same engine and settings.

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_page import SearchPage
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    path = '' # str | The view parameters of the address after content/search, e.g. /(text)/easter/(class)/2,16/(offset)/10; empty: the empty search page. (optional) (default to '')
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The site's search page (content/search) as its template sees it: the search of view parameters, the filter bar (content types, sort orders), the active filters, \"Did you mean\", the page of hits and the pager's numbers, from the same engine and settings.
        api_response = api_instance.search_page(path=path, if_none_match=if_none_match)
        print("The response of SearchApi->search_page:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_page: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **path** | **str**| The view parameters of the address after content/search, e.g. /(text)/easter/(class)/2,16/(offset)/10; empty: the empty search page. | [optional] [default to &#39;&#39;]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**SearchPage**](SearchPage.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The site&#39;s search page (content/search) as its template sees it: the search of view parameters, the filter bar (content types, sort orders), the active filters, \&quot;Did you mean\&quot;, the page of hits and the pager&#39;s numbers, from the same engine and settings. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A problem: bad_request. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_query**
> SearchResults search_query(q=q, classes=classes, subtree=subtree, sections=sections, published_after=published_after, published_before=published_before, language=language, sort=sort, facets=facets, limit=limit, offset=offset, if_none_match=if_none_match)

Search: hits with highlights, filters, sort and facets.

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_results import SearchResults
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    q = 'q_example' # str | The text; empty finds everything the filters allow. (optional)
    classes = ['classes_example'] # List[str] | Class identifiers. (optional)
    subtree = [56] # List[int] | Node ids: only below these. (optional)
    sections = [56] # List[int] | Section ids. (optional)
    published_after = 'published_after_example' # str | ISO 8601 date or time. (optional)
    published_before = 'published_before_example' # str | ISO 8601 date or time. (optional)
    language = 'language_example' # str |  (optional)
    sort = relevance # str |  (optional) (default to relevance)
    facets = ['facets_example'] # List[str] |  (optional)
    limit = 10 # int |  (optional) (default to 10)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Search: hits with highlights, filters, sort and facets.
        api_response = api_instance.search_query(q=q, classes=classes, subtree=subtree, sections=sections, published_after=published_after, published_before=published_before, language=language, sort=sort, facets=facets, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of SearchApi->search_query:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_query: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| The text; empty finds everything the filters allow. | [optional] 
 **classes** | [**List[str]**](str.md)| Class identifiers. | [optional] 
 **subtree** | [**List[int]**](int.md)| Node ids: only below these. | [optional] 
 **sections** | [**List[int]**](int.md)| Section ids. | [optional] 
 **published_after** | **str**| ISO 8601 date or time. | [optional] 
 **published_before** | **str**| ISO 8601 date or time. | [optional] 
 **language** | **str**|  | [optional] 
 **sort** | **str**|  | [optional] [default to relevance]
 **facets** | [**List[str]**](str.md)|  | [optional] 
 **limit** | **int**|  | [optional] [default to 10]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**SearchResults**](SearchResults.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Search: hits with highlights, filters, sort and facets. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A problem: bad_request. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_saved_alert_get**
> SearchSavedAlert search_saved_alert_get(id, if_none_match=if_none_match)

Whether a saved search of the requester has an alert, and when it last ran and told.

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_saved_alert import SearchSavedAlert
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    id = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Whether a saved search of the requester has an alert, and when it last ran and told.
        api_response = api_instance.search_saved_alert_get(id, if_none_match=if_none_match)
        print("The response of SearchApi->search_saved_alert_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_saved_alert_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**SearchSavedAlert**](SearchSavedAlert.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Whether a saved search of the requester has an alert, and when it last ran and told. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_saved_alert_set**
> SearchSavedAlert search_saved_alert_set(id, search_saved_alert_set_request)

Switches the alert of a saved search on or off: a user notification when new hits are published (cronjob searchalerts.php, at most AlertNotificationsPerDay a day).

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_saved_alert import SearchSavedAlert
from exponentialcms_client.models.search_saved_alert_set_request import SearchSavedAlertSetRequest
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    id = 56 # int | 
    search_saved_alert_set_request = exponentialcms_client.SearchSavedAlertSetRequest() # SearchSavedAlertSetRequest | 

    try:
        # Switches the alert of a saved search on or off: a user notification when new hits are published (cronjob searchalerts.php, at most AlertNotificationsPerDay a day).
        api_response = api_instance.search_saved_alert_set(id, search_saved_alert_set_request)
        print("The response of SearchApi->search_saved_alert_set:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_saved_alert_set: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **search_saved_alert_set_request** | [**SearchSavedAlertSetRequest**](SearchSavedAlertSetRequest.md)|  | 

### Return type

[**SearchSavedAlert**](SearchSavedAlert.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Switches the alert of a saved search on or off: a user notification when new hits are published (cronjob searchalerts.php, at most AlertNotificationsPerDay a day). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: alert_limit. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_saved_create**
> SearchSaved search_saved_create(search_saved_create_request)

Saves a search (text, section, subtree) under a name; the same search again keeps one entry and takes the new name.

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_saved import SearchSaved
from exponentialcms_client.models.search_saved_create_request import SearchSavedCreateRequest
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    search_saved_create_request = exponentialcms_client.SearchSavedCreateRequest() # SearchSavedCreateRequest | 

    try:
        # Saves a search (text, section, subtree) under a name; the same search again keeps one entry and takes the new name.
        api_response = api_instance.search_saved_create(search_saved_create_request)
        print("The response of SearchApi->search_saved_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_saved_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_saved_create_request** | [**SearchSavedCreateRequest**](SearchSavedCreateRequest.md)|  | 

### Return type

[**SearchSaved**](SearchSaved.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Saves a search (text, section, subtree) under a name; the same search again keeps one entry and takes the new name. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**422** | A problem: invalid, refused. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_saved_delete**
> SearchSavedRemoved search_saved_delete(id)

Removes a saved search of the requester.

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_saved_removed import SearchSavedRemoved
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    id = 56 # int | 

    try:
        # Removes a saved search of the requester.
        api_response = api_instance.search_saved_delete(id)
        print("The response of SearchApi->search_saved_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_saved_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**SearchSavedRemoved**](SearchSavedRemoved.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Removes a saved search of the requester. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_saved_list**
> SearchSavedList search_saved_list(if_none_match=if_none_match)

The requester's saved searches.

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_saved_list import SearchSavedList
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The requester's saved searches.
        api_response = api_instance.search_saved_list(if_none_match=if_none_match)
        print("The response of SearchApi->search_saved_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_saved_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**SearchSavedList**](SearchSavedList.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The requester&#39;s saved searches. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_saved_run**
> SearchResults search_saved_run(id, limit=limit, offset=offset, if_none_match=if_none_match)

Runs a saved search: the hits as search.query answers them.

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_results import SearchResults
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    id = 56 # int | 
    limit = 10 # int |  (optional) (default to 10)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Runs a saved search: the hits as search.query answers them.
        api_response = api_instance.search_saved_run(id, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of SearchApi->search_saved_run:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_saved_run: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **limit** | **int**|  | [optional] [default to 10]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**SearchResults**](SearchResults.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Runs a saved search: the hits as search.query answers them. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A problem: bad_request. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_similar**
> SearchSimilar search_similar(node_id, classes=classes, same_class=same_class, limit=limit, if_none_match=if_none_match)

Similar content: the telling words of a location the requester may read, searched again; hits by read rights, never the location itself.

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_similar import SearchSimilar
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    node_id = 56 # int | 
    classes = ['classes_example'] # List[str] | Class identifiers; default: every class the contract shows the requester. (optional)
    same_class = True # bool | true: only content of the location's class. (optional)
    limit = 5 # int |  (optional) (default to 5)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Similar content: the telling words of a location the requester may read, searched again; hits by read rights, never the location itself.
        api_response = api_instance.search_similar(node_id, classes=classes, same_class=same_class, limit=limit, if_none_match=if_none_match)
        print("The response of SearchApi->search_similar:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_similar: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 
 **classes** | [**List[str]**](str.md)| Class identifiers; default: every class the contract shows the requester. | [optional] 
 **same_class** | **bool**| true: only content of the location&#39;s class. | [optional] 
 **limit** | **int**|  | [optional] [default to 5]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**SearchSimilar**](SearchSimilar.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Similar content: the telling words of a location the requester may read, searched again; hits by read rights, never the location itself. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A problem: bad_request. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_spell**
> SearchSpelling search_spell(q, if_none_match=if_none_match)

Spelling: the text as the engine's spell checker corrects it (ezfind); the kernel's engine has none and answers supported false.

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_spelling import SearchSpelling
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    q = 'q_example' # str | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Spelling: the text as the engine's spell checker corrects it (ezfind); the kernel's engine has none and answers supported false.
        api_response = api_instance.search_spell(q, if_none_match=if_none_match)
        print("The response of SearchApi->search_spell:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_spell: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**SearchSpelling**](SearchSpelling.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Spelling: the text as the engine&#39;s spell checker corrects it (ezfind); the kernel&#39;s engine has none and answers supported false. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A problem: bad_request. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_suggest**
> SearchSuggestions search_suggest(q, limit=limit, if_none_match=if_none_match)

Type-ahead: titles of content and phrases others searched for that start like the text.

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_suggestions import SearchSuggestions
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    q = 'q_example' # str | 
    limit = 6 # int |  (optional) (default to 6)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Type-ahead: titles of content and phrases others searched for that start like the text.
        api_response = api_instance.search_suggest(q, limit=limit, if_none_match=if_none_match)
        print("The response of SearchApi->search_suggest:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_suggest: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | 
 **limit** | **int**|  | [optional] [default to 6]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**SearchSuggestions**](SearchSuggestions.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Type-ahead: titles of content and phrases others searched for that start like the text. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A problem: bad_request. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_top**
> SearchTopPhrases search_top(limit=limit, offset=offset, zero_hits=zero_hits, if_none_match=if_none_match)

The phrases searched for most, with how many hits they got on average.

Optional: part of the feature set search; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.search_top_phrases import SearchTopPhrases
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
    api_instance = exponentialcms_client.SearchApi(api_client)
    limit = 20 # int |  (optional) (default to 20)
    offset = 0 # int |  (optional) (default to 0)
    zero_hits = True # bool | true: only phrases that found nothing (content to write). (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The phrases searched for most, with how many hits they got on average.
        api_response = api_instance.search_top(limit=limit, offset=offset, zero_hits=zero_hits, if_none_match=if_none_match)
        print("The response of SearchApi->search_top:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search_top: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 20]
 **offset** | **int**|  | [optional] [default to 0]
 **zero_hits** | **bool**| true: only phrases that found nothing (content to write). | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**SearchTopPhrases**](SearchTopPhrases.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The phrases searched for most, with how many hits they got on average. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

