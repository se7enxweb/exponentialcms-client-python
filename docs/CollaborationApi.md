# exponentialcms_client.CollaborationApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**collaboration_groups**](CollaborationApi.md#collaboration_groups) | **GET** /collaboration/groups | The requester&#39;s collaboration groups, with their item and unread counts.
[**collaboration_groups_create**](CollaborationApi.md#collaboration_groups_create) | **POST** /collaboration/groups | Creates a group of the requester, as the collaboration page does.
[**collaboration_groups_delete**](CollaborationApi.md#collaboration_groups_delete) | **DELETE** /collaboration/groups/{id} | Deletes a group of the requester and its subgroups; their items go to the main group, never away.
[**collaboration_groups_rename**](CollaborationApi.md#collaboration_groups_rename) | **PATCH** /collaboration/groups/{id} | Renames a group of the requester; never the main group.
[**collaboration_item**](CollaborationApi.md#collaboration_item) | **GET** /collaboration/items/{id} | One item with its participants and messages (by user id and name only). Reading it does not mark it read.
[**collaboration_items**](CollaborationApi.md#collaboration_items) | **GET** /collaboration/items | The requester&#39;s collaboration items by group, state, role, type and read state, newest first.
[**collaboration_items_mark_read**](CollaborationApi.md#collaboration_items_mark_read) | **POST** /collaboration/items/{id}/read | Marks an item and its messages read for the requester, as opening it on the collaboration page does.
[**collaboration_items_move**](CollaborationApi.md#collaboration_items_move) | **POST** /collaboration/items/{id}/group | Files an item the requester takes part in into one of the requester&#39;s groups.
[**collaboration_messages_add**](CollaborationApi.md#collaboration_messages_add) | **POST** /collaboration/items/{id}/messages | Adds a message to an item, as the comment of the approval page does: only while the item is open or waiting.


# **collaboration_groups**
> CollaborationGroups collaboration_groups(if_none_match=if_none_match)

The requester's collaboration groups, with their item and unread counts.

Optional: part of the feature set collaboration; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.collaboration_groups import CollaborationGroups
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
    api_instance = exponentialcms_client.CollaborationApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The requester's collaboration groups, with their item and unread counts.
        api_response = api_instance.collaboration_groups(if_none_match=if_none_match)
        print("The response of CollaborationApi->collaboration_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CollaborationApi->collaboration_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**CollaborationGroups**](CollaborationGroups.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The requester&#39;s collaboration groups, with their item and unread counts. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **collaboration_groups_create**
> CollaborationGroup collaboration_groups_create(collaboration_groups_create_request)

Creates a group of the requester, as the collaboration page does.

Optional: part of the feature set collaboration; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.collaboration_group import CollaborationGroup
from exponentialcms_client.models.collaboration_groups_create_request import CollaborationGroupsCreateRequest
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
    api_instance = exponentialcms_client.CollaborationApi(api_client)
    collaboration_groups_create_request = exponentialcms_client.CollaborationGroupsCreateRequest() # CollaborationGroupsCreateRequest | 

    try:
        # Creates a group of the requester, as the collaboration page does.
        api_response = api_instance.collaboration_groups_create(collaboration_groups_create_request)
        print("The response of CollaborationApi->collaboration_groups_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CollaborationApi->collaboration_groups_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **collaboration_groups_create_request** | [**CollaborationGroupsCreateRequest**](CollaborationGroupsCreateRequest.md)|  | 

### Return type

[**CollaborationGroup**](CollaborationGroup.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Creates a group of the requester, as the collaboration page does. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: parent_not_found, not_found. |  -  |
**409** | A problem: duplicate_title, too_deep, too_many_groups. |  -  |
**422** | A problem: empty_title, invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **collaboration_groups_delete**
> CollaborationGroupDeleted collaboration_groups_delete(id)

Deletes a group of the requester and its subgroups; their items go to the main group, never away.

Optional: part of the feature set collaboration; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.collaboration_group_deleted import CollaborationGroupDeleted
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
    api_instance = exponentialcms_client.CollaborationApi(api_client)
    id = 56 # int | 

    try:
        # Deletes a group of the requester and its subgroups; their items go to the main group, never away.
        api_response = api_instance.collaboration_groups_delete(id)
        print("The response of CollaborationApi->collaboration_groups_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CollaborationApi->collaboration_groups_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**CollaborationGroupDeleted**](CollaborationGroupDeleted.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Deletes a group of the requester and its subgroups; their items go to the main group, never away. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: group_not_found, not_found. |  -  |
**409** | A problem: main_group. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **collaboration_groups_rename**
> CollaborationGroup collaboration_groups_rename(id, collaboration_groups_rename_request)

Renames a group of the requester; never the main group.

Optional: part of the feature set collaboration; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.collaboration_group import CollaborationGroup
from exponentialcms_client.models.collaboration_groups_rename_request import CollaborationGroupsRenameRequest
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
    api_instance = exponentialcms_client.CollaborationApi(api_client)
    id = 56 # int | 
    collaboration_groups_rename_request = exponentialcms_client.CollaborationGroupsRenameRequest() # CollaborationGroupsRenameRequest | 

    try:
        # Renames a group of the requester; never the main group.
        api_response = api_instance.collaboration_groups_rename(id, collaboration_groups_rename_request)
        print("The response of CollaborationApi->collaboration_groups_rename:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CollaborationApi->collaboration_groups_rename: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **collaboration_groups_rename_request** | [**CollaborationGroupsRenameRequest**](CollaborationGroupsRenameRequest.md)|  | 

### Return type

[**CollaborationGroup**](CollaborationGroup.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Renames a group of the requester; never the main group. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: group_not_found, not_found. |  -  |
**409** | A problem: main_group. |  -  |
**422** | A problem: empty_title, invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **collaboration_item**
> CollaborationItemDetail collaboration_item(id, message_limit=message_limit, message_offset=message_offset, if_none_match=if_none_match)

One item with its participants and messages (by user id and name only). Reading it does not mark it read.

Optional: part of the feature set collaboration; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.collaboration_item_detail import CollaborationItemDetail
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
    api_instance = exponentialcms_client.CollaborationApi(api_client)
    id = 56 # int | 
    message_limit = 50 # int |  (optional) (default to 50)
    message_offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # One item with its participants and messages (by user id and name only). Reading it does not mark it read.
        api_response = api_instance.collaboration_item(id, message_limit=message_limit, message_offset=message_offset, if_none_match=if_none_match)
        print("The response of CollaborationApi->collaboration_item:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CollaborationApi->collaboration_item: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **message_limit** | **int**|  | [optional] [default to 50]
 **message_offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**CollaborationItemDetail**](CollaborationItemDetail.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One item with its participants and messages (by user id and name only). Reading it does not mark it read. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **collaboration_items**
> CollaborationItems collaboration_items(group_id=group_id, status=status, role=role, type=type, read=read, limit=limit, offset=offset, if_none_match=if_none_match)

The requester's collaboration items by group, state, role, type and read state, newest first.

Optional: part of the feature set collaboration; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.collaboration_items import CollaborationItems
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
    api_instance = exponentialcms_client.CollaborationApi(api_client)
    group_id = 0 # int | 0: every group. (optional) (default to 0)
    status = all # str |  (optional) (default to all)
    role = all # str |  (optional) (default to all)
    type = 'type_example' # str | A collaboration type (ezapprove ...). (optional)
    read = all # str |  (optional) (default to all)
    limit = 20 # int |  (optional) (default to 20)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The requester's collaboration items by group, state, role, type and read state, newest first.
        api_response = api_instance.collaboration_items(group_id=group_id, status=status, role=role, type=type, read=read, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of CollaborationApi->collaboration_items:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CollaborationApi->collaboration_items: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **int**| 0: every group. | [optional] [default to 0]
 **status** | **str**|  | [optional] [default to all]
 **role** | **str**|  | [optional] [default to all]
 **type** | **str**| A collaboration type (ezapprove ...). | [optional] 
 **read** | **str**|  | [optional] [default to all]
 **limit** | **int**|  | [optional] [default to 20]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**CollaborationItems**](CollaborationItems.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The requester&#39;s collaboration items by group, state, role, type and read state, newest first. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: group_not_found, not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **collaboration_items_mark_read**
> CollaborationItem collaboration_items_mark_read(id)

Marks an item and its messages read for the requester, as opening it on the collaboration page does.

Optional: part of the feature set collaboration; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.collaboration_item import CollaborationItem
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
    api_instance = exponentialcms_client.CollaborationApi(api_client)
    id = 56 # int | 

    try:
        # Marks an item and its messages read for the requester, as opening it on the collaboration page does.
        api_response = api_instance.collaboration_items_mark_read(id)
        print("The response of CollaborationApi->collaboration_items_mark_read:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CollaborationApi->collaboration_items_mark_read: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**CollaborationItem**](CollaborationItem.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Marks an item and its messages read for the requester, as opening it on the collaboration page does. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: no_handler. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **collaboration_items_move**
> CollaborationItem collaboration_items_move(id, collaboration_items_move_request)

Files an item the requester takes part in into one of the requester's groups.

Optional: part of the feature set collaboration; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.collaboration_item import CollaborationItem
from exponentialcms_client.models.collaboration_items_move_request import CollaborationItemsMoveRequest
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
    api_instance = exponentialcms_client.CollaborationApi(api_client)
    id = 56 # int | 
    collaboration_items_move_request = exponentialcms_client.CollaborationItemsMoveRequest() # CollaborationItemsMoveRequest | 

    try:
        # Files an item the requester takes part in into one of the requester's groups.
        api_response = api_instance.collaboration_items_move(id, collaboration_items_move_request)
        print("The response of CollaborationApi->collaboration_items_move:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CollaborationApi->collaboration_items_move: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **collaboration_items_move_request** | [**CollaborationItemsMoveRequest**](CollaborationItemsMoveRequest.md)|  | 

### Return type

[**CollaborationItem**](CollaborationItem.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Files an item the requester takes part in into one of the requester&#39;s groups. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: group_not_found, not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **collaboration_messages_add**
> CollaborationMessage collaboration_messages_add(id, collaboration_messages_add_request)

Adds a message to an item, as the comment of the approval page does: only while the item is open or waiting.

Optional: part of the feature set collaboration; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.collaboration_message import CollaborationMessage
from exponentialcms_client.models.collaboration_messages_add_request import CollaborationMessagesAddRequest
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
    api_instance = exponentialcms_client.CollaborationApi(api_client)
    id = 56 # int | 
    collaboration_messages_add_request = exponentialcms_client.CollaborationMessagesAddRequest() # CollaborationMessagesAddRequest | 

    try:
        # Adds a message to an item, as the comment of the approval page does: only while the item is open or waiting.
        api_response = api_instance.collaboration_messages_add(id, collaboration_messages_add_request)
        print("The response of CollaborationApi->collaboration_messages_add:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CollaborationApi->collaboration_messages_add: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **collaboration_messages_add_request** | [**CollaborationMessagesAddRequest**](CollaborationMessagesAddRequest.md)|  | 

### Return type

[**CollaborationMessage**](CollaborationMessage.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Adds a message to an item, as the comment of the approval page does: only while the item is open or waiting. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: closed, no_messages. |  -  |
**422** | A problem: empty, too_long, invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

