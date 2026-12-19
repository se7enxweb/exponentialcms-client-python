# exponentialcms_client.EditorialApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**editorial_approval_approve**](EditorialApi.md#editorial_approval_approve) | **POST** /editorial/approvals/{itemId}/approve | Approves a waiting approval as one of its approvers; the approval workflow then publishes the version (workflow cronjob).
[**editorial_approval_comment**](EditorialApi.md#editorial_approval_comment) | **POST** /editorial/approvals/{itemId}/comments | Adds a comment to a collaboration item the requester takes part in, while it is open or waiting (as the approval page).
[**editorial_approval_reject**](EditorialApi.md#editorial_approval_reject) | **POST** /editorial/approvals/{itemId}/reject | Rejects a waiting approval as one of its approvers.
[**editorial_capabilities**](EditorialApi.md#editorial_capabilities) | **GET** /editorial/capabilities | What a client needs to know before it edits: settings, upload limit, languages.
[**editorial_content_create**](EditorialApi.md#editorial_content_create) | **POST** /editorial/content | Creates content below a location (GraphQL createContent), a draft unless publish is true.
[**editorial_diff**](EditorialApi.md#editorial_diff) | **GET** /editorial/objects/{objectId}/diff | The field-wise difference of two versions of an object.
[**editorial_drafts_create**](EditorialApi.md#editorial_drafts_create) | **POST** /editorial/objects/{objectId}/drafts | Creates a draft of an object, from the current or a given version, in a language.
[**editorial_drafts_discard**](EditorialApi.md#editorial_drafts_discard) | **POST** /editorial/objects/{objectId}/versions/{version}/discard | Discards a draft the requester may remove.
[**editorial_drafts_form**](EditorialApi.md#editorial_drafts_form) | **GET** /editorial/objects/{objectId}/versions/{version}/form | What the edit form of a draft of the requester shows (content/edit/edit.tpl): the object, its class, the language, the fields with their datatype and stored value, and the session&#39;s form token. The form posts to content/edit.
[**editorial_drafts_publish**](EditorialApi.md#editorial_drafts_publish) | **POST** /editorial/objects/{objectId}/versions/{version}/publish | Publishes a draft of the requester through content/publish (its workflows, an approval or a wait-until-date event, apply).
[**editorial_drafts_update**](EditorialApi.md#editorial_drafts_update) | **PATCH** /editorial/objects/{objectId}/versions/{version} | Writes field values into a draft of the requester, the same version (no new one); the fields not given keep their value (GraphQL updateDraft).
[**editorial_editing**](EditorialApi.md#editorial_editing) | **GET** /editorial/objects/{objectId}/editing | Who is editing an object: its drafts changed in the last hour, by version, language and author id.
[**editorial_inbox**](EditorialApi.md#editorial_inbox) | **GET** /editorial/inbox | The collaboration inbox of the requester: approvals and other items, newest first.
[**editorial_location_add**](EditorialApi.md#editorial_location_add) | **POST** /editorial/objects/{objectId}/locations | Places content at one more location (GraphQL addLocation).
[**editorial_location_hide**](EditorialApi.md#editorial_location_hide) | **POST** /editorial/locations/{nodeId}/hide | Hides a location and what is below it (GraphQL hideContent).
[**editorial_location_move**](EditorialApi.md#editorial_location_move) | **POST** /editorial/locations/{nodeId}/move | Moves a location below another (GraphQL moveContent).
[**editorial_location_remove**](EditorialApi.md#editorial_location_remove) | **DELETE** /editorial/locations/{nodeId} | Removes a location, to the trash by default (GraphQL deleteContent).
[**editorial_location_reveal**](EditorialApi.md#editorial_location_reveal) | **POST** /editorial/locations/{nodeId}/reveal | Reveals a hidden location (GraphQL revealContent).
[**editorial_lock_acquire**](EditorialApi.md#editorial_lock_acquire) | **POST** /editorial/objects/{objectId}/lock | Takes the edit lock of an object in a language, or extends one&#39;s own; 409 locked while another user holds it.
[**editorial_lock_force_release**](EditorialApi.md#editorial_lock_force_release) | **POST** /editorial/objects/{objectId}/lock/force-release | Breaks the edit lock of another user (content/unlock); the break is audited and its holder told at the next store.
[**editorial_lock_get**](EditorialApi.md#editorial_lock_get) | **GET** /editorial/objects/{objectId}/lock | Who holds an object in a language for editing, since when and until when.
[**editorial_lock_release**](EditorialApi.md#editorial_lock_release) | **POST** /editorial/objects/{objectId}/lock/release | Gives back one&#39;s own edit lock of an object in a language.
[**editorial_my_drafts**](EditorialApi.md#editorial_my_drafts) | **GET** /editorial/my-drafts | The drafts of the requester, newest first (content/draft).
[**editorial_preview_token**](EditorialApi.md#editorial_preview_token) | **POST** /editorial/objects/{objectId}/versions/{version}/preview-token | A short-lived token to read a version with preview(token:) (GraphQL createPreviewToken).
[**editorial_schedule**](EditorialApi.md#editorial_schedule) | **GET** /editorial/objects/{objectId}/schedule | When an object is to be published and taken down, and whether its class can be scheduled.
[**editorial_schedule_set**](EditorialApi.md#editorial_schedule_set) | **POST** /editorial/objects/{objectId}/versions/{version}/schedule | Writes the publish and take-down dates into a draft of the requester, and publishes it to wait for the date when asked.
[**editorial_translation_add**](EditorialApi.md#editorial_translation_add) | **POST** /editorial/objects/{objectId}/translations/{language} | Adds a translation copied from the main language, with these fields (GraphQL translateContent).
[**editorial_translation_remove**](EditorialApi.md#editorial_translation_remove) | **DELETE** /editorial/objects/{objectId}/translations/{language} | Removes a translation (content/removetranslation); never the main or the last language.
[**editorial_version**](EditorialApi.md#editorial_version) | **GET** /editorial/objects/{objectId}/versions/{version} | One version of an object.
[**editorial_versions**](EditorialApi.md#editorial_versions) | **GET** /editorial/objects/{objectId}/versions | The versions of an object the requester may read, newest first.


# **editorial_approval_approve**
> EditorialInboxItem editorial_approval_approve(item_id, editorial_approval_approve_request=editorial_approval_approve_request)

Approves a waiting approval as one of its approvers; the approval workflow then publishes the version (workflow cronjob).

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_approval_approve_request import EditorialApprovalApproveRequest
from exponentialcms_client.models.editorial_inbox_item import EditorialInboxItem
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    item_id = 56 # int | 
    editorial_approval_approve_request = exponentialcms_client.EditorialApprovalApproveRequest() # EditorialApprovalApproveRequest |  (optional)

    try:
        # Approves a waiting approval as one of its approvers; the approval workflow then publishes the version (workflow cronjob).
        api_response = api_instance.editorial_approval_approve(item_id, editorial_approval_approve_request=editorial_approval_approve_request)
        print("The response of EditorialApi->editorial_approval_approve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_approval_approve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **item_id** | **int**|  | 
 **editorial_approval_approve_request** | [**EditorialApprovalApproveRequest**](EditorialApprovalApproveRequest.md)|  | [optional] 

### Return type

[**EditorialInboxItem**](EditorialInboxItem.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Approves a waiting approval as one of its approvers; the approval workflow then publishes the version (workflow cronjob). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_approval_comment**
> EditorialInboxItem editorial_approval_comment(item_id, editorial_approval_comment_request)

Adds a comment to a collaboration item the requester takes part in, while it is open or waiting (as the approval page).

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_approval_comment_request import EditorialApprovalCommentRequest
from exponentialcms_client.models.editorial_inbox_item import EditorialInboxItem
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    item_id = 56 # int | 
    editorial_approval_comment_request = exponentialcms_client.EditorialApprovalCommentRequest() # EditorialApprovalCommentRequest | 

    try:
        # Adds a comment to a collaboration item the requester takes part in, while it is open or waiting (as the approval page).
        api_response = api_instance.editorial_approval_comment(item_id, editorial_approval_comment_request)
        print("The response of EditorialApi->editorial_approval_comment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_approval_comment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **item_id** | **int**|  | 
 **editorial_approval_comment_request** | [**EditorialApprovalCommentRequest**](EditorialApprovalCommentRequest.md)|  | 

### Return type

[**EditorialInboxItem**](EditorialInboxItem.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Adds a comment to a collaboration item the requester takes part in, while it is open or waiting (as the approval page). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: closed, no_messages. |  -  |
**422** | A problem: invalid, too_long. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_approval_reject**
> EditorialInboxItem editorial_approval_reject(item_id, editorial_approval_reject_request=editorial_approval_reject_request)

Rejects a waiting approval as one of its approvers.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_approval_reject_request import EditorialApprovalRejectRequest
from exponentialcms_client.models.editorial_inbox_item import EditorialInboxItem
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    item_id = 56 # int | 
    editorial_approval_reject_request = exponentialcms_client.EditorialApprovalRejectRequest() # EditorialApprovalRejectRequest |  (optional)

    try:
        # Rejects a waiting approval as one of its approvers.
        api_response = api_instance.editorial_approval_reject(item_id, editorial_approval_reject_request=editorial_approval_reject_request)
        print("The response of EditorialApi->editorial_approval_reject:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_approval_reject: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **item_id** | **int**|  | 
 **editorial_approval_reject_request** | [**EditorialApprovalRejectRequest**](EditorialApprovalRejectRequest.md)|  | [optional] 

### Return type

[**EditorialInboxItem**](EditorialInboxItem.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Rejects a waiting approval as one of its approvers. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_capabilities**
> EditorialCapabilities editorial_capabilities(if_none_match=if_none_match)

What a client needs to know before it edits: settings, upload limit, languages.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_capabilities import EditorialCapabilities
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # What a client needs to know before it edits: settings, upload limit, languages.
        api_response = api_instance.editorial_capabilities(if_none_match=if_none_match)
        print("The response of EditorialApi->editorial_capabilities:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_capabilities: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EditorialCapabilities**](EditorialCapabilities.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | What a client needs to know before it edits: settings, upload limit, languages. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_content_create**
> EditorialContentResult editorial_content_create(editorial_content_create_request)

Creates content below a location (GraphQL createContent), a draft unless publish is true.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_content_create_request import EditorialContentCreateRequest
from exponentialcms_client.models.editorial_content_result import EditorialContentResult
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    editorial_content_create_request = exponentialcms_client.EditorialContentCreateRequest() # EditorialContentCreateRequest | 

    try:
        # Creates content below a location (GraphQL createContent), a draft unless publish is true.
        api_response = api_instance.editorial_content_create(editorial_content_create_request)
        print("The response of EditorialApi->editorial_content_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_content_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **editorial_content_create_request** | [**EditorialContentCreateRequest**](EditorialContentCreateRequest.md)|  | 

### Return type

[**EditorialContentResult**](EditorialContentResult.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Creates content below a location (GraphQL createContent), a draft unless publish is true. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_diff**
> EditorialDiff editorial_diff(object_id, var_from, to=to, language=language, if_none_match=if_none_match)

The field-wise difference of two versions of an object.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_diff import EditorialDiff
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    var_from = 56 # int | 
    to = 56 # int | Default: the current version. (optional)
    language = 'language_example' # str | Default: the object's main language. (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The field-wise difference of two versions of an object.
        api_response = api_instance.editorial_diff(object_id, var_from, to=to, language=language, if_none_match=if_none_match)
        print("The response of EditorialApi->editorial_diff:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_diff: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **var_from** | **int**|  | 
 **to** | **int**| Default: the current version. | [optional] 
 **language** | **str**| Default: the object&#39;s main language. | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EditorialDiff**](EditorialDiff.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The field-wise difference of two versions of an object. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_drafts_create**
> EditorialVersion editorial_drafts_create(object_id, if_match=if_match, editorial_drafts_create_request=editorial_drafts_create_request)

Creates a draft of an object, from the current or a given version, in a language.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_drafts_create_request import EditorialDraftsCreateRequest
from exponentialcms_client.models.editorial_version import EditorialVersion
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    if_match = 'if_match_example' # str | The ETag of what the change is about, as the client read it: 412 conflict when it changed since. Without it the change is not checked. (optional)
    editorial_drafts_create_request = exponentialcms_client.EditorialDraftsCreateRequest() # EditorialDraftsCreateRequest |  (optional)

    try:
        # Creates a draft of an object, from the current or a given version, in a language.
        api_response = api_instance.editorial_drafts_create(object_id, if_match=if_match, editorial_drafts_create_request=editorial_drafts_create_request)
        print("The response of EditorialApi->editorial_drafts_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_drafts_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **if_match** | **str**| The ETag of what the change is about, as the client read it: 412 conflict when it changed since. Without it the change is not checked. | [optional] 
 **editorial_drafts_create_request** | [**EditorialDraftsCreateRequest**](EditorialDraftsCreateRequest.md)|  | [optional] 

### Return type

[**EditorialVersion**](EditorialVersion.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Creates a draft of an object, from the current or a given version, in a language. |  * ETag -  <br>  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_drafts_discard**
> EditorialVersion editorial_drafts_discard(object_id, version)

Discards a draft the requester may remove.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_version import EditorialVersion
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    version = 56 # int | 

    try:
        # Discards a draft the requester may remove.
        api_response = api_instance.editorial_drafts_discard(object_id, version)
        print("The response of EditorialApi->editorial_drafts_discard:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_drafts_discard: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **version** | **int**|  | 

### Return type

[**EditorialVersion**](EditorialVersion.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Discards a draft the requester may remove. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_drafts_form**
> EditorialForm editorial_drafts_form(object_id, version, language=language, if_none_match=if_none_match)

What the edit form of a draft of the requester shows (content/edit/edit.tpl): the object, its class, the language, the fields with their datatype and stored value, and the session's form token. The form posts to content/edit.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_form import EditorialForm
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    version = 56 # int | 
    language = 'language_example' # str | Default: the draft's initial language. (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # What the edit form of a draft of the requester shows (content/edit/edit.tpl): the object, its class, the language, the fields with their datatype and stored value, and the session's form token. The form posts to content/edit.
        api_response = api_instance.editorial_drafts_form(object_id, version, language=language, if_none_match=if_none_match)
        print("The response of EditorialApi->editorial_drafts_form:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_drafts_form: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **version** | **int**|  | 
 **language** | **str**| Default: the draft&#39;s initial language. | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EditorialForm**](EditorialForm.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | What the edit form of a draft of the requester shows (content/edit/edit.tpl): the object, its class, the language, the fields with their datatype and stored value, and the session&#39;s form token. The form posts to content/edit. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: not_a_draft. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_drafts_publish**
> EditorialScheduleResult editorial_drafts_publish(object_id, version, if_match=if_match, editorial_drafts_publish_request=editorial_drafts_publish_request)

Publishes a draft of the requester through content/publish (its workflows, an approval or a wait-until-date event, apply).

Optimistic concurrency: with expectedVersion, 409 conflict when another version than that one is published now; with If-Match (the ETag of the draft), 412 conflict when the draft changed since it was read. Nothing is published then. Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_drafts_publish_request import EditorialDraftsPublishRequest
from exponentialcms_client.models.editorial_schedule_result import EditorialScheduleResult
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    version = 56 # int | 
    if_match = 'if_match_example' # str | The ETag of what the change is about, as the client read it: 412 conflict when it changed since. Without it the change is not checked. (optional)
    editorial_drafts_publish_request = exponentialcms_client.EditorialDraftsPublishRequest() # EditorialDraftsPublishRequest |  (optional)

    try:
        # Publishes a draft of the requester through content/publish (its workflows, an approval or a wait-until-date event, apply).
        api_response = api_instance.editorial_drafts_publish(object_id, version, if_match=if_match, editorial_drafts_publish_request=editorial_drafts_publish_request)
        print("The response of EditorialApi->editorial_drafts_publish:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_drafts_publish: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **version** | **int**|  | 
 **if_match** | **str**| The ETag of what the change is about, as the client read it: 412 conflict when it changed since. Without it the change is not checked. | [optional] 
 **editorial_drafts_publish_request** | [**EditorialDraftsPublishRequest**](EditorialDraftsPublishRequest.md)|  | [optional] 

### Return type

[**EditorialScheduleResult**](EditorialScheduleResult.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Publishes a draft of the requester through content/publish (its workflows, an approval or a wait-until-date event, apply). |  * ETag -  <br>  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: conflict, not_a_draft. |  -  |
**412** | A problem: conflict. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_drafts_update**
> EditorialVersion editorial_drafts_update(object_id, version, editorial_drafts_update_request, if_match=if_match)

Writes field values into a draft of the requester, the same version (no new one); the fields not given keep their value (GraphQL updateDraft).

The fields take the encoding of editorial.content.create (EditorialField). The rules are content/edit: the author of the draft who may edit the object in the language. With If-Match (the ETag of editorial.version, editorial.drafts.create or an earlier update): 412 conflict when the draft changed since; nothing is written. The answer carries the new ETag. Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_drafts_update_request import EditorialDraftsUpdateRequest
from exponentialcms_client.models.editorial_version import EditorialVersion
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    version = 56 # int | 
    editorial_drafts_update_request = exponentialcms_client.EditorialDraftsUpdateRequest() # EditorialDraftsUpdateRequest | 
    if_match = 'if_match_example' # str | The ETag of what the change is about, as the client read it: 412 conflict when it changed since. Without it the change is not checked. (optional)

    try:
        # Writes field values into a draft of the requester, the same version (no new one); the fields not given keep their value (GraphQL updateDraft).
        api_response = api_instance.editorial_drafts_update(object_id, version, editorial_drafts_update_request, if_match=if_match)
        print("The response of EditorialApi->editorial_drafts_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_drafts_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **version** | **int**|  | 
 **editorial_drafts_update_request** | [**EditorialDraftsUpdateRequest**](EditorialDraftsUpdateRequest.md)|  | 
 **if_match** | **str**| The ETag of what the change is about, as the client read it: 412 conflict when it changed since. Without it the change is not checked. | [optional] 

### Return type

[**EditorialVersion**](EditorialVersion.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Writes field values into a draft of the requester, the same version (no new one); the fields not given keep their value (GraphQL updateDraft). |  * ETag -  <br>  * X-Exponential-Schema -  <br>  |
**400** | A problem: bad_request. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: not_a_draft. |  -  |
**412** | A problem: conflict. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_editing**
> EditorialEditing editorial_editing(object_id, if_none_match=if_none_match)

Who is editing an object: its drafts changed in the last hour, by version, language and author id.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_editing import EditorialEditing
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Who is editing an object: its drafts changed in the last hour, by version, language and author id.
        api_response = api_instance.editorial_editing(object_id, if_none_match=if_none_match)
        print("The response of EditorialApi->editorial_editing:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_editing: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EditorialEditing**](EditorialEditing.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Who is editing an object: its drafts changed in the last hour, by version, language and author id. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_inbox**
> EditorialInbox editorial_inbox(status=status, role=role, type=type, limit=limit, offset=offset, if_none_match=if_none_match)

The collaboration inbox of the requester: approvals and other items, newest first.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_inbox import EditorialInbox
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    status = all # str |  (optional) (default to all)
    role = all # str |  (optional) (default to all)
    type = 'type_example' # str | A collaboration type (ezapprove ...). (optional)
    limit = 20 # int |  (optional) (default to 20)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The collaboration inbox of the requester: approvals and other items, newest first.
        api_response = api_instance.editorial_inbox(status=status, role=role, type=type, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of EditorialApi->editorial_inbox:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_inbox: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **status** | **str**|  | [optional] [default to all]
 **role** | **str**|  | [optional] [default to all]
 **type** | **str**| A collaboration type (ezapprove ...). | [optional] 
 **limit** | **int**|  | [optional] [default to 20]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EditorialInbox**](EditorialInbox.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The collaboration inbox of the requester: approvals and other items, newest first. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_location_add**
> EditorialContentResult editorial_location_add(object_id, editorial_location_add_request)

Places content at one more location (GraphQL addLocation).

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_content_result import EditorialContentResult
from exponentialcms_client.models.editorial_location_add_request import EditorialLocationAddRequest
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    editorial_location_add_request = exponentialcms_client.EditorialLocationAddRequest() # EditorialLocationAddRequest | 

    try:
        # Places content at one more location (GraphQL addLocation).
        api_response = api_instance.editorial_location_add(object_id, editorial_location_add_request)
        print("The response of EditorialApi->editorial_location_add:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_location_add: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **editorial_location_add_request** | [**EditorialLocationAddRequest**](EditorialLocationAddRequest.md)|  | 

### Return type

[**EditorialContentResult**](EditorialContentResult.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Places content at one more location (GraphQL addLocation). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_location_hide**
> EditorialContentResult editorial_location_hide(node_id)

Hides a location and what is below it (GraphQL hideContent).

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_content_result import EditorialContentResult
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    node_id = 56 # int | 

    try:
        # Hides a location and what is below it (GraphQL hideContent).
        api_response = api_instance.editorial_location_hide(node_id)
        print("The response of EditorialApi->editorial_location_hide:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_location_hide: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 

### Return type

[**EditorialContentResult**](EditorialContentResult.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Hides a location and what is below it (GraphQL hideContent). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_location_move**
> EditorialContentResult editorial_location_move(node_id, editorial_location_move_request)

Moves a location below another (GraphQL moveContent).

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_content_result import EditorialContentResult
from exponentialcms_client.models.editorial_location_move_request import EditorialLocationMoveRequest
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    node_id = 56 # int | 
    editorial_location_move_request = exponentialcms_client.EditorialLocationMoveRequest() # EditorialLocationMoveRequest | 

    try:
        # Moves a location below another (GraphQL moveContent).
        api_response = api_instance.editorial_location_move(node_id, editorial_location_move_request)
        print("The response of EditorialApi->editorial_location_move:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_location_move: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 
 **editorial_location_move_request** | [**EditorialLocationMoveRequest**](EditorialLocationMoveRequest.md)|  | 

### Return type

[**EditorialContentResult**](EditorialContentResult.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Moves a location below another (GraphQL moveContent). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_location_remove**
> EditorialContentResult editorial_location_remove(node_id, editorial_location_remove_request=editorial_location_remove_request)

Removes a location, to the trash by default (GraphQL deleteContent).

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_content_result import EditorialContentResult
from exponentialcms_client.models.editorial_location_remove_request import EditorialLocationRemoveRequest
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    node_id = 56 # int | 
    editorial_location_remove_request = exponentialcms_client.EditorialLocationRemoveRequest() # EditorialLocationRemoveRequest |  (optional)

    try:
        # Removes a location, to the trash by default (GraphQL deleteContent).
        api_response = api_instance.editorial_location_remove(node_id, editorial_location_remove_request=editorial_location_remove_request)
        print("The response of EditorialApi->editorial_location_remove:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_location_remove: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 
 **editorial_location_remove_request** | [**EditorialLocationRemoveRequest**](EditorialLocationRemoveRequest.md)|  | [optional] 

### Return type

[**EditorialContentResult**](EditorialContentResult.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Removes a location, to the trash by default (GraphQL deleteContent). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_location_reveal**
> EditorialContentResult editorial_location_reveal(node_id)

Reveals a hidden location (GraphQL revealContent).

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_content_result import EditorialContentResult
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    node_id = 56 # int | 

    try:
        # Reveals a hidden location (GraphQL revealContent).
        api_response = api_instance.editorial_location_reveal(node_id)
        print("The response of EditorialApi->editorial_location_reveal:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_location_reveal: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 

### Return type

[**EditorialContentResult**](EditorialContentResult.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Reveals a hidden location (GraphQL revealContent). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_lock_acquire**
> EditorialLock editorial_lock_acquire(object_id, editorial_lock_acquire_request=editorial_lock_acquire_request)

Takes the edit lock of an object in a language, or extends one's own; 409 locked while another user holds it.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_lock import EditorialLock
from exponentialcms_client.models.editorial_lock_acquire_request import EditorialLockAcquireRequest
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    editorial_lock_acquire_request = exponentialcms_client.EditorialLockAcquireRequest() # EditorialLockAcquireRequest |  (optional)

    try:
        # Takes the edit lock of an object in a language, or extends one's own; 409 locked while another user holds it.
        api_response = api_instance.editorial_lock_acquire(object_id, editorial_lock_acquire_request=editorial_lock_acquire_request)
        print("The response of EditorialApi->editorial_lock_acquire:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_lock_acquire: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **editorial_lock_acquire_request** | [**EditorialLockAcquireRequest**](EditorialLockAcquireRequest.md)|  | [optional] 

### Return type

[**EditorialLock**](EditorialLock.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Takes the edit lock of an object in a language, or extends one&#39;s own; 409 locked while another user holds it. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: locked. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_lock_force_release**
> EditorialLock editorial_lock_force_release(object_id, editorial_lock_force_release_request=editorial_lock_force_release_request)

Breaks the edit lock of another user (content/unlock); the break is audited and its holder told at the next store.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_lock import EditorialLock
from exponentialcms_client.models.editorial_lock_force_release_request import EditorialLockForceReleaseRequest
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    editorial_lock_force_release_request = exponentialcms_client.EditorialLockForceReleaseRequest() # EditorialLockForceReleaseRequest |  (optional)

    try:
        # Breaks the edit lock of another user (content/unlock); the break is audited and its holder told at the next store.
        api_response = api_instance.editorial_lock_force_release(object_id, editorial_lock_force_release_request=editorial_lock_force_release_request)
        print("The response of EditorialApi->editorial_lock_force_release:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_lock_force_release: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **editorial_lock_force_release_request** | [**EditorialLockForceReleaseRequest**](EditorialLockForceReleaseRequest.md)|  | [optional] 

### Return type

[**EditorialLock**](EditorialLock.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Breaks the edit lock of another user (content/unlock); the break is audited and its holder told at the next store. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_lock_get**
> EditorialLock editorial_lock_get(object_id, language=language, if_none_match=if_none_match)

Who holds an object in a language for editing, since when and until when.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_lock import EditorialLock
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    language = 'language_example' # str | Default: the object's main language. (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Who holds an object in a language for editing, since when and until when.
        api_response = api_instance.editorial_lock_get(object_id, language=language, if_none_match=if_none_match)
        print("The response of EditorialApi->editorial_lock_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_lock_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **language** | **str**| Default: the object&#39;s main language. | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EditorialLock**](EditorialLock.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Who holds an object in a language for editing, since when and until when. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_lock_release**
> EditorialLock editorial_lock_release(object_id, editorial_lock_force_release_request=editorial_lock_force_release_request)

Gives back one's own edit lock of an object in a language.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_lock import EditorialLock
from exponentialcms_client.models.editorial_lock_force_release_request import EditorialLockForceReleaseRequest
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    editorial_lock_force_release_request = exponentialcms_client.EditorialLockForceReleaseRequest() # EditorialLockForceReleaseRequest |  (optional)

    try:
        # Gives back one's own edit lock of an object in a language.
        api_response = api_instance.editorial_lock_release(object_id, editorial_lock_force_release_request=editorial_lock_force_release_request)
        print("The response of EditorialApi->editorial_lock_release:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_lock_release: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **editorial_lock_force_release_request** | [**EditorialLockForceReleaseRequest**](EditorialLockForceReleaseRequest.md)|  | [optional] 

### Return type

[**EditorialLock**](EditorialLock.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Gives back one&#39;s own edit lock of an object in a language. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_my_drafts**
> EditorialMyDraftPage editorial_my_drafts(limit=limit, offset=offset, if_none_match=if_none_match)

The drafts of the requester, newest first (content/draft).

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_my_draft_page import EditorialMyDraftPage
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    limit = 20 # int |  (optional) (default to 20)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The drafts of the requester, newest first (content/draft).
        api_response = api_instance.editorial_my_drafts(limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of EditorialApi->editorial_my_drafts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_my_drafts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 20]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EditorialMyDraftPage**](EditorialMyDraftPage.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The drafts of the requester, newest first (content/draft). |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_preview_token**
> EditorialPreviewToken editorial_preview_token(object_id, version, editorial_preview_token_request=editorial_preview_token_request)

A short-lived token to read a version with preview(token:) (GraphQL createPreviewToken).

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_preview_token import EditorialPreviewToken
from exponentialcms_client.models.editorial_preview_token_request import EditorialPreviewTokenRequest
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    version = 56 # int | 
    editorial_preview_token_request = exponentialcms_client.EditorialPreviewTokenRequest() # EditorialPreviewTokenRequest |  (optional)

    try:
        # A short-lived token to read a version with preview(token:) (GraphQL createPreviewToken).
        api_response = api_instance.editorial_preview_token(object_id, version, editorial_preview_token_request=editorial_preview_token_request)
        print("The response of EditorialApi->editorial_preview_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_preview_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **version** | **int**|  | 
 **editorial_preview_token_request** | [**EditorialPreviewTokenRequest**](EditorialPreviewTokenRequest.md)|  | [optional] 

### Return type

[**EditorialPreviewToken**](EditorialPreviewToken.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A short-lived token to read a version with preview(token:) (GraphQL createPreviewToken). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_schedule**
> EditorialSchedule editorial_schedule(object_id, if_none_match=if_none_match)

When an object is to be published and taken down, and whether its class can be scheduled.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_schedule import EditorialSchedule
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # When an object is to be published and taken down, and whether its class can be scheduled.
        api_response = api_instance.editorial_schedule(object_id, if_none_match=if_none_match)
        print("The response of EditorialApi->editorial_schedule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_schedule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EditorialSchedule**](EditorialSchedule.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | When an object is to be published and taken down, and whether its class can be scheduled. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_schedule_set**
> EditorialScheduleResult editorial_schedule_set(object_id, version, editorial_schedule_set_request=editorial_schedule_set_request)

Writes the publish and take-down dates into a draft of the requester, and publishes it to wait for the date when asked.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_schedule_result import EditorialScheduleResult
from exponentialcms_client.models.editorial_schedule_set_request import EditorialScheduleSetRequest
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    version = 56 # int | 
    editorial_schedule_set_request = exponentialcms_client.EditorialScheduleSetRequest() # EditorialScheduleSetRequest |  (optional)

    try:
        # Writes the publish and take-down dates into a draft of the requester, and publishes it to wait for the date when asked.
        api_response = api_instance.editorial_schedule_set(object_id, version, editorial_schedule_set_request=editorial_schedule_set_request)
        print("The response of EditorialApi->editorial_schedule_set:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_schedule_set: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **version** | **int**|  | 
 **editorial_schedule_set_request** | [**EditorialScheduleSetRequest**](EditorialScheduleSetRequest.md)|  | [optional] 

### Return type

[**EditorialScheduleResult**](EditorialScheduleResult.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Writes the publish and take-down dates into a draft of the requester, and publishes it to wait for the date when asked. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_translation_add**
> EditorialContentResult editorial_translation_add(object_id, language, editorial_translation_add_request=editorial_translation_add_request)

Adds a translation copied from the main language, with these fields (GraphQL translateContent).

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_content_result import EditorialContentResult
from exponentialcms_client.models.editorial_translation_add_request import EditorialTranslationAddRequest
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    language = 'language_example' # str | 
    editorial_translation_add_request = exponentialcms_client.EditorialTranslationAddRequest() # EditorialTranslationAddRequest |  (optional)

    try:
        # Adds a translation copied from the main language, with these fields (GraphQL translateContent).
        api_response = api_instance.editorial_translation_add(object_id, language, editorial_translation_add_request=editorial_translation_add_request)
        print("The response of EditorialApi->editorial_translation_add:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_translation_add: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **language** | **str**|  | 
 **editorial_translation_add_request** | [**EditorialTranslationAddRequest**](EditorialTranslationAddRequest.md)|  | [optional] 

### Return type

[**EditorialContentResult**](EditorialContentResult.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Adds a translation copied from the main language, with these fields (GraphQL translateContent). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_translation_remove**
> EditorialContentResult editorial_translation_remove(object_id, language)

Removes a translation (content/removetranslation); never the main or the last language.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_content_result import EditorialContentResult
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    language = 'language_example' # str | 

    try:
        # Removes a translation (content/removetranslation); never the main or the last language.
        api_response = api_instance.editorial_translation_remove(object_id, language)
        print("The response of EditorialApi->editorial_translation_remove:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_translation_remove: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **language** | **str**|  | 

### Return type

[**EditorialContentResult**](EditorialContentResult.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Removes a translation (content/removetranslation); never the main or the last language. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**409** | A problem: last_language, main_language. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_version**
> EditorialVersion editorial_version(object_id, version, if_none_match=if_none_match)

One version of an object.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_version import EditorialVersion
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    version = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # One version of an object.
        api_response = api_instance.editorial_version(object_id, version, if_none_match=if_none_match)
        print("The response of EditorialApi->editorial_version:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_version: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **version** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EditorialVersion**](EditorialVersion.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One version of an object. |  * ETag -  <br>  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **editorial_versions**
> EditorialVersionPage editorial_versions(object_id, status=status, limit=limit, offset=offset, if_none_match=if_none_match)

The versions of an object the requester may read, newest first.

Optional: part of the feature set editorial; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.editorial_version_page import EditorialVersionPage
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
    api_instance = exponentialcms_client.EditorialApi(api_client)
    object_id = 56 # int | 
    status = all # str |  (optional) (default to all)
    limit = 20 # int |  (optional) (default to 20)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The versions of an object the requester may read, newest first.
        api_response = api_instance.editorial_versions(object_id, status=status, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of EditorialApi->editorial_versions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EditorialApi->editorial_versions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **status** | **str**|  | [optional] [default to all]
 **limit** | **int**|  | [optional] [default to 20]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**EditorialVersionPage**](EditorialVersionPage.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The versions of an object the requester may read, newest first. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

