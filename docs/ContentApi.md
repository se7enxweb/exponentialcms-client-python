# exponentialcms_client.ContentApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_content**](ContentApi.md#get_content) | **GET** /content/{contentId} | Content by its id.
[**get_content_by_remote_id**](ContentApi.md#get_content_by_remote_id) | **GET** /content/remote/{remoteId} | Content by its remote id.
[**get_location**](ContentApi.md#get_location) | **GET** /locations/{locationId} | The content at a location.
[**list_children**](ContentApi.md#list_children) | **GET** /locations/{locationId}/children | The content below a location.
[**resolve_path**](ContentApi.md#resolve_path) | **GET** /resolve | The content at a URL alias of the site (/about/company).
[**search**](ContentApi.md#search) | **GET** /search | Search with the search engine of the site.


# **get_content**
> Content get_content(content_id, lang=lang, image_aliases=image_aliases, if_none_match=if_none_match)

Content by its id.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.content import Content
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
    api_instance = exponentialcms_client.ContentApi(api_client)
    content_id = 56 # int | The content object id.
    lang = 'lang_example' # str | The translation to read (eng-GB); default: the siteaccess languages in order. (optional)
    image_aliases = 'image_aliases_example' # str | Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Content by its id.
        api_response = api_instance.get_content(content_id, lang=lang, image_aliases=image_aliases, if_none_match=if_none_match)
        print("The response of ContentApi->get_content:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_content: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **content_id** | **int**| The content object id. | 
 **lang** | **str**| The translation to read (eng-GB); default: the siteaccess languages in order. | [optional] 
 **image_aliases** | **str**| Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**Content**](Content.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * ETag -  <br>  * X-Exponential-Schema -  <br>  * X-Exponential-Cache-Tags -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**404** | Not there, or not readable by this user. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_content_by_remote_id**
> Content get_content_by_remote_id(remote_id, lang=lang, image_aliases=image_aliases, if_none_match=if_none_match)

Content by its remote id.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.content import Content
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
    api_instance = exponentialcms_client.ContentApi(api_client)
    remote_id = 'remote_id_example' # str | The remote id of the content object.
    lang = 'lang_example' # str | The translation to read (eng-GB); default: the siteaccess languages in order. (optional)
    image_aliases = 'image_aliases_example' # str | Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Content by its remote id.
        api_response = api_instance.get_content_by_remote_id(remote_id, lang=lang, image_aliases=image_aliases, if_none_match=if_none_match)
        print("The response of ContentApi->get_content_by_remote_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_content_by_remote_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **remote_id** | **str**| The remote id of the content object. | 
 **lang** | **str**| The translation to read (eng-GB); default: the siteaccess languages in order. | [optional] 
 **image_aliases** | **str**| Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**Content**](Content.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * ETag -  <br>  * X-Exponential-Schema -  <br>  * X-Exponential-Cache-Tags -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**404** | Not there, or not readable by this user. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_location**
> Content get_location(location_id, lang=lang, image_aliases=image_aliases, if_none_match=if_none_match)

The content at a location.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.content import Content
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
    api_instance = exponentialcms_client.ContentApi(api_client)
    location_id = 56 # int | The location (node) id.
    lang = 'lang_example' # str | The translation to read (eng-GB); default: the siteaccess languages in order. (optional)
    image_aliases = 'image_aliases_example' # str | Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The content at a location.
        api_response = api_instance.get_location(location_id, lang=lang, image_aliases=image_aliases, if_none_match=if_none_match)
        print("The response of ContentApi->get_location:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_location: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **location_id** | **int**| The location (node) id. | 
 **lang** | **str**| The translation to read (eng-GB); default: the siteaccess languages in order. | [optional] 
 **image_aliases** | **str**| Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**Content**](Content.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * ETag -  <br>  * X-Exponential-Schema -  <br>  * X-Exponential-Cache-Tags -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**404** | Not there, or not readable by this user. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_children**
> ContentPage list_children(location_id, lang=lang, image_aliases=image_aliases, limit=limit, offset=offset, cursor=cursor, sort=sort, order=order, var_class=var_class, depth=depth, if_none_match=if_none_match)

The content below a location.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.content_page import ContentPage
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
    api_instance = exponentialcms_client.ContentApi(api_client)
    location_id = 56 # int | The location (node) id.
    lang = 'lang_example' # str | The translation to read (eng-GB); default: the siteaccess languages in order. (optional)
    image_aliases = 'image_aliases_example' # str | Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). (optional)
    limit = 56 # int | Items per page (rest.ini DefaultLimit, at most MaxLimit). (optional)
    offset = 56 # int | Items to skip. (optional)
    cursor = 'cursor_example' # str | The nextCursor of the page before (instead of offset). (optional)
    sort = 'sort_example' # str | What the list is sorted by; default: the sorting of the parent location. (optional)
    order = 'order_example' # str | ASC or DESC (with sort). (optional)
    var_class = 'var_class_example' # str | Comma separated class identifiers: only these. (optional)
    depth = 56 # int | How deep (default 1: the children). (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The content below a location.
        api_response = api_instance.list_children(location_id, lang=lang, image_aliases=image_aliases, limit=limit, offset=offset, cursor=cursor, sort=sort, order=order, var_class=var_class, depth=depth, if_none_match=if_none_match)
        print("The response of ContentApi->list_children:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->list_children: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **location_id** | **int**| The location (node) id. | 
 **lang** | **str**| The translation to read (eng-GB); default: the siteaccess languages in order. | [optional] 
 **image_aliases** | **str**| Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). | [optional] 
 **limit** | **int**| Items per page (rest.ini DefaultLimit, at most MaxLimit). | [optional] 
 **offset** | **int**| Items to skip. | [optional] 
 **cursor** | **str**| The nextCursor of the page before (instead of offset). | [optional] 
 **sort** | **str**| What the list is sorted by; default: the sorting of the parent location. | [optional] 
 **order** | **str**| ASC or DESC (with sort). | [optional] 
 **var_class** | **str**| Comma separated class identifiers: only these. | [optional] 
 **depth** | **int**| How deep (default 1: the children). | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**ContentPage**](ContentPage.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * ETag -  <br>  * X-Exponential-Schema -  <br>  * X-Exponential-Cache-Tags -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**404** | Not there, or not readable by this user. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **resolve_path**
> Content resolve_path(url_alias=url_alias, path=path, lang=lang, image_aliases=image_aliases, if_none_match=if_none_match)

The content at a URL alias of the site (/about/company).

Send urlAlias; path is the same parameter under its old name, deprecated. One of them is required (400 without).

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.content import Content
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
    api_instance = exponentialcms_client.ContentApi(api_client)
    url_alias = 'url_alias_example' # str | The URL alias; / is the root of the siteaccess. (optional)
    path = 'path_example' # str | Deprecated since 6.0.15, use urlAlias: the URL alias; urlAlias wins when both are sent. (optional)
    lang = 'lang_example' # str | The translation to read (eng-GB); default: the siteaccess languages in order. (optional)
    image_aliases = 'image_aliases_example' # str | Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The content at a URL alias of the site (/about/company).
        api_response = api_instance.resolve_path(url_alias=url_alias, path=path, lang=lang, image_aliases=image_aliases, if_none_match=if_none_match)
        print("The response of ContentApi->resolve_path:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->resolve_path: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **url_alias** | **str**| The URL alias; / is the root of the siteaccess. | [optional] 
 **path** | **str**| Deprecated since 6.0.15, use urlAlias: the URL alias; urlAlias wins when both are sent. | [optional] 
 **lang** | **str**| The translation to read (eng-GB); default: the siteaccess languages in order. | [optional] 
 **image_aliases** | **str**| Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**Content**](Content.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * ETag -  <br>  * X-Exponential-Schema -  <br>  * X-Exponential-Cache-Tags -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**404** | Not there, or not readable by this user. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search**
> ContentPage search(q, var_class=var_class, parent_location_id=parent_location_id, lang=lang, image_aliases=image_aliases, limit=limit, offset=offset, cursor=cursor, if_none_match=if_none_match)

Search with the search engine of the site.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.content_page import ContentPage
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
    api_instance = exponentialcms_client.ContentApi(api_client)
    q = 'q_example' # str | The words to search for.
    var_class = 'var_class_example' # str | Comma separated class identifiers: only these. (optional)
    parent_location_id = 56 # int | Only items below this location (default: the root of the siteaccess). (optional)
    lang = 'lang_example' # str | The translation to read (eng-GB); default: the siteaccess languages in order. (optional)
    image_aliases = 'image_aliases_example' # str | Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). (optional)
    limit = 56 # int | Items per page (rest.ini DefaultLimit, at most MaxLimit). (optional)
    offset = 56 # int | Items to skip. (optional)
    cursor = 'cursor_example' # str | The nextCursor of the page before (instead of offset). (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Search with the search engine of the site.
        api_response = api_instance.search(q, var_class=var_class, parent_location_id=parent_location_id, lang=lang, image_aliases=image_aliases, limit=limit, offset=offset, cursor=cursor, if_none_match=if_none_match)
        print("The response of ContentApi->search:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->search: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| The words to search for. | 
 **var_class** | **str**| Comma separated class identifiers: only these. | [optional] 
 **parent_location_id** | **int**| Only items below this location (default: the root of the siteaccess). | [optional] 
 **lang** | **str**| The translation to read (eng-GB); default: the siteaccess languages in order. | [optional] 
 **image_aliases** | **str**| Comma separated image aliases each image field lists (default rest.ini ImageAliases[]). | [optional] 
 **limit** | **int**| Items per page (rest.ini DefaultLimit, at most MaxLimit). | [optional] 
 **offset** | **int**| Items to skip. | [optional] 
 **cursor** | **str**| The nextCursor of the page before (instead of offset). | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**ContentPage**](ContentPage.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * ETag -  <br>  * X-Exponential-Schema -  <br>  * X-Exponential-Cache-Tags -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

