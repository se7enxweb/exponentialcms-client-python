# exponentialcms_client.UsersApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**users_get**](UsersApi.md#users_get) | **GET** /users/{id} | One account: its state, sign-ins, groups, every role assignment with its limitation, and the profile fields the field rule lets through.
[**users_groups**](UsersApi.md#users_groups) | **GET** /users/groups | The user groups below the users root, in tree order, with their members, subgroups and the roles assigned to each.
[**users_list**](UsersApi.md#users_list) | **GET** /users | The user accounts as the page Check user accounts lists them: filter, search, order and paging; state, last sign-in, groups and roles.


# **users_get**
> UsersUser users_get(id, if_none_match=if_none_match)

One account: its state, sign-ins, groups, every role assignment with its limitation, and the profile fields the field rule lets through.

Optional: part of the feature set users; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.users_user import UsersUser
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
    api_instance = exponentialcms_client.UsersApi(api_client)
    id = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # One account: its state, sign-ins, groups, every role assignment with its limitation, and the profile fields the field rule lets through.
        api_response = api_instance.users_get(id, if_none_match=if_none_match)
        print("The response of UsersApi->users_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsersApi->users_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**UsersUser**](UsersUser.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One account: its state, sign-ins, groups, every role assignment with its limitation, and the profile fields the field rule lets through. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**503** | A problem: unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **users_groups**
> UsersGroups users_groups(if_none_match=if_none_match)

The user groups below the users root, in tree order, with their members, subgroups and the roles assigned to each.

Optional: part of the feature set users; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.users_groups import UsersGroups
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
    api_instance = exponentialcms_client.UsersApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The user groups below the users root, in tree order, with their members, subgroups and the roles assigned to each.
        api_response = api_instance.users_groups(if_none_match=if_none_match)
        print("The response of UsersApi->users_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsersApi->users_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**UsersGroups**](UsersGroups.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The user groups below the users root, in tree order, with their members, subgroups and the roles assigned to each. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**503** | A problem: unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **users_list**
> UsersList users_list(filter=filter, days=days, group_node_id=group_node_id, q=q, sort=sort, order=order, limit=limit, offset=offset, if_none_match=if_none_match)

The user accounts as the page Check user accounts lists them: filter, search, order and paging; state, last sign-in, groups and roles.

Optional: part of the feature set users; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.users_list import UsersList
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
    api_instance = exponentialcms_client.UsersApi(api_client)
    filter = all # str | duplicate_email only with role/assign; inactive uses days. (optional) (default to all)
    days = 180 # int | inactive: not seen for this many days. (optional) (default to 180)
    group_node_id = 56 # int | Only accounts placed below this group node. (optional)
    q = 'q_example' # str | Text the login or name contains (also the address with role/assign). (optional)
    sort = name # str | email only with role/assign. (optional) (default to name)
    order = asc # str |  (optional) (default to asc)
    limit = 25 # int |  (optional) (default to 25)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The user accounts as the page Check user accounts lists them: filter, search, order and paging; state, last sign-in, groups and roles.
        api_response = api_instance.users_list(filter=filter, days=days, group_node_id=group_node_id, q=q, sort=sort, order=order, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of UsersApi->users_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsersApi->users_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **filter** | **str**| duplicate_email only with role/assign; inactive uses days. | [optional] [default to all]
 **days** | **int**| inactive: not seen for this many days. | [optional] [default to 180]
 **group_node_id** | **int**| Only accounts placed below this group node. | [optional] 
 **q** | **str**| Text the login or name contains (also the address with role/assign). | [optional] 
 **sort** | **str**| email only with role/assign. | [optional] [default to name]
 **order** | **str**|  | [optional] [default to asc]
 **limit** | **int**|  | [optional] [default to 25]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**UsersList**](UsersList.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The user accounts as the page Check user accounts lists them: filter, search, order and paging; state, last sign-in, groups and roles. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**503** | A problem: unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

