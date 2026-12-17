# exponentialcms_client.MediaApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**media_aliases**](MediaApi.md#media_aliases) | **GET** /media/aliases | The image aliases of the site: sizes, filters and the formats it negotiates.
[**media_focal_point_set**](MediaApi.md#media_focal_point_set) | **POST** /media/images/{contentId}/{attribute}/focal-point | Sets (or removes, with null) the focal point and the crop rectangle of an image field in a draft of the requester.
[**media_image**](MediaApi.md#media_image) | **GET** /media/images/{contentId}/{attribute} | An image field: its variations, a srcset, the focal point and crop, the alternative text.
[**media_metadata**](MediaApi.md#media_metadata) | **GET** /media/files/{contentId}/{attribute} | An image or file field: name, type, size, dimensions, PDF pages and EXIF without position.
[**media_upload_commit**](MediaApi.md#media_upload_commit) | **POST** /media/uploads/{uploadId}/commit | Writes a received and checked upload into its field of the draft (the draft is not published).
[**media_upload_sign**](MediaApi.md#media_upload_sign) | **POST** /media/uploads | A short-lived signed address to send one file to, for a file field of a draft of the requester.
[**media_upload_status**](MediaApi.md#media_upload_status) | **GET** /media/uploads/{uploadId} | An upload of the requester: received, refused with the reason, committed.


# **media_aliases**
> MediaAliases media_aliases(if_none_match=if_none_match)

The image aliases of the site: sizes, filters and the formats it negotiates.

Optional: part of the feature set media; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.media_aliases import MediaAliases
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
    api_instance = exponentialcms_client.MediaApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The image aliases of the site: sizes, filters and the formats it negotiates.
        api_response = api_instance.media_aliases(if_none_match=if_none_match)
        print("The response of MediaApi->media_aliases:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->media_aliases: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**MediaAliases**](MediaAliases.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The image aliases of the site: sizes, filters and the formats it negotiates. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **media_focal_point_set**
> MediaFocalPointResult media_focal_point_set(content_id, attribute, media_focal_point_set_request)

Sets (or removes, with null) the focal point and the crop rectangle of an image field in a draft of the requester.

Optional: part of the feature set media; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.media_focal_point_result import MediaFocalPointResult
from exponentialcms_client.models.media_focal_point_set_request import MediaFocalPointSetRequest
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
    api_instance = exponentialcms_client.MediaApi(api_client)
    content_id = 56 # int | 
    attribute = 'attribute_example' # str | 
    media_focal_point_set_request = exponentialcms_client.MediaFocalPointSetRequest() # MediaFocalPointSetRequest | 

    try:
        # Sets (or removes, with null) the focal point and the crop rectangle of an image field in a draft of the requester.
        api_response = api_instance.media_focal_point_set(content_id, attribute, media_focal_point_set_request)
        print("The response of MediaApi->media_focal_point_set:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->media_focal_point_set: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **content_id** | **int**|  | 
 **attribute** | **str**|  | 
 **media_focal_point_set_request** | [**MediaFocalPointSetRequest**](MediaFocalPointSetRequest.md)|  | 

### Return type

[**MediaFocalPointResult**](MediaFocalPointResult.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Sets (or removes, with null) the focal point and the crop rectangle of an image field in a draft of the requester. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **media_image**
> MediaImage media_image(content_id, attribute, language=language, aliases=aliases, if_none_match=if_none_match)

An image field: its variations, a srcset, the focal point and crop, the alternative text.

Optional: part of the feature set media; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.media_image import MediaImage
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
    api_instance = exponentialcms_client.MediaApi(api_client)
    content_id = 56 # int | 
    attribute = 'attribute_example' # str | 
    language = 'language_example' # str |  (optional)
    aliases = ['aliases_example'] # List[str] | The aliases to answer (default: every alias of AliasList[]). (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # An image field: its variations, a srcset, the focal point and crop, the alternative text.
        api_response = api_instance.media_image(content_id, attribute, language=language, aliases=aliases, if_none_match=if_none_match)
        print("The response of MediaApi->media_image:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->media_image: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **content_id** | **int**|  | 
 **attribute** | **str**|  | 
 **language** | **str**|  | [optional] 
 **aliases** | [**List[str]**](str.md)| The aliases to answer (default: every alias of AliasList[]). | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**MediaImage**](MediaImage.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | An image field: its variations, a srcset, the focal point and crop, the alternative text. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **media_metadata**
> MediaMetadata media_metadata(content_id, attribute, language=language, if_none_match=if_none_match)

An image or file field: name, type, size, dimensions, PDF pages and EXIF without position.

Optional: part of the feature set media; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.media_metadata import MediaMetadata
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
    api_instance = exponentialcms_client.MediaApi(api_client)
    content_id = 56 # int | 
    attribute = 'attribute_example' # str | 
    language = 'language_example' # str |  (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # An image or file field: name, type, size, dimensions, PDF pages and EXIF without position.
        api_response = api_instance.media_metadata(content_id, attribute, language=language, if_none_match=if_none_match)
        print("The response of MediaApi->media_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->media_metadata: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **content_id** | **int**|  | 
 **attribute** | **str**|  | 
 **language** | **str**|  | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**MediaMetadata**](MediaMetadata.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | An image or file field: name, type, size, dimensions, PDF pages and EXIF without position. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **media_upload_commit**
> MediaUpload media_upload_commit(upload_id, media_upload_commit_request=media_upload_commit_request)

Writes a received and checked upload into its field of the draft (the draft is not published).

Optional: part of the feature set media; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.media_upload import MediaUpload
from exponentialcms_client.models.media_upload_commit_request import MediaUploadCommitRequest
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
    api_instance = exponentialcms_client.MediaApi(api_client)
    upload_id = 'upload_id_example' # str | 
    media_upload_commit_request = exponentialcms_client.MediaUploadCommitRequest() # MediaUploadCommitRequest |  (optional)

    try:
        # Writes a received and checked upload into its field of the draft (the draft is not published).
        api_response = api_instance.media_upload_commit(upload_id, media_upload_commit_request=media_upload_commit_request)
        print("The response of MediaApi->media_upload_commit:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->media_upload_commit: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **upload_id** | **str**|  | 
 **media_upload_commit_request** | [**MediaUploadCommitRequest**](MediaUploadCommitRequest.md)|  | [optional] 

### Return type

[**MediaUpload**](MediaUpload.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Writes a received and checked upload into its field of the draft (the draft is not published). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **media_upload_sign**
> MediaUploadSigned media_upload_sign(media_upload_sign_request)

A short-lived signed address to send one file to, for a file field of a draft of the requester.

Optional: part of the feature set media; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.media_upload_sign_request import MediaUploadSignRequest
from exponentialcms_client.models.media_upload_signed import MediaUploadSigned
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
    api_instance = exponentialcms_client.MediaApi(api_client)
    media_upload_sign_request = exponentialcms_client.MediaUploadSignRequest() # MediaUploadSignRequest | 

    try:
        # A short-lived signed address to send one file to, for a file field of a draft of the requester.
        api_response = api_instance.media_upload_sign(media_upload_sign_request)
        print("The response of MediaApi->media_upload_sign:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->media_upload_sign: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **media_upload_sign_request** | [**MediaUploadSignRequest**](MediaUploadSignRequest.md)|  | 

### Return type

[**MediaUploadSigned**](MediaUploadSigned.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A short-lived signed address to send one file to, for a file field of a draft of the requester. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **media_upload_status**
> MediaUpload media_upload_status(upload_id, if_none_match=if_none_match)

An upload of the requester: received, refused with the reason, committed.

Optional: part of the feature set media; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.media_upload import MediaUpload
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
    api_instance = exponentialcms_client.MediaApi(api_client)
    upload_id = 'upload_id_example' # str | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # An upload of the requester: received, refused with the reason, committed.
        api_response = api_instance.media_upload_status(upload_id, if_none_match=if_none_match)
        print("The response of MediaApi->media_upload_status:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->media_upload_status: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **upload_id** | **str**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**MediaUpload**](MediaUpload.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | An upload of the requester: received, refused with the reason, committed. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

