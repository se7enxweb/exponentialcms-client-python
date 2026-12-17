# exponentialcms_client.ObjectsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**objects_relations**](ObjectsApi.md#objects_relations) | **GET** /objects/relations/{objectId} | The objects related to an object, outgoing and reverse, with the kind of relation (common, embed, link, attribute).
[**objects_relations_add**](ObjectsApi.md#objects_relations_add) | **POST** /objects/relations/{objectId}/drafts/{version}/add | Relates objects to the requester&#39;s own draft (common relations), as Add related objects of the edit form; the object itself and relations it has already are skipped.
[**objects_relations_remove**](ObjectsApi.md#objects_relations_remove) | **POST** /objects/relations/{objectId}/drafts/{version}/remove | Takes common relations off the requester&#39;s own draft, as Remove of the edit form&#39;s related objects; relations from the fields (embed, link, attribute) stay.
[**objects_sections**](ObjectsApi.md#objects_sections) | **GET** /objects/sections | The sections of the installation.
[**objects_sections_assign**](ObjectsApi.md#objects_sections_assign) | **POST** /objects/sections/{sectionId}/assign | Gives a section to the object of a node and, by scope, the objects below it, as the page section/assign does.
[**objects_states**](ObjectsApi.md#objects_states) | **GET** /objects/states/{objectId} | The object&#39;s state in each state group.
[**objects_states_set**](ObjectsApi.md#objects_states_set) | **PUT** /objects/states/{objectId} | Sets states of an object as the page state/assign does: group/state identifiers, one per group, each one the requester may assign.
[**objects_trash**](ObjectsApi.md#objects_trash) | **GET** /objects/trash | The trash, newest first, by words in the name.
[**objects_trash_purge**](ObjectsApi.md#objects_trash_purge) | **POST** /objects/trash/purge | Purges objects of the trash for good, as Remove on the trash page does; an id not in the trash is skipped, never touched.
[**objects_trash_restore**](ObjectsApi.md#objects_trash_restore) | **POST** /objects/trash/{objectId}/restore | Restores an object of the trash below its original parent, or below parentNodeId, as the page content/restore does.


# **objects_relations**
> ObjectsRelations objects_relations(object_id, direction=direction, limit=limit, if_none_match=if_none_match)

The objects related to an object, outgoing and reverse, with the kind of relation (common, embed, link, attribute).

Optional: part of the feature set objects; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.objects_relations import ObjectsRelations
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
    api_instance = exponentialcms_client.ObjectsApi(api_client)
    object_id = 56 # int | 
    direction = both # str |  (optional) (default to both)
    limit = 50 # int |  (optional) (default to 50)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The objects related to an object, outgoing and reverse, with the kind of relation (common, embed, link, attribute).
        api_response = api_instance.objects_relations(object_id, direction=direction, limit=limit, if_none_match=if_none_match)
        print("The response of ObjectsApi->objects_relations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ObjectsApi->objects_relations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **direction** | **str**|  | [optional] [default to both]
 **limit** | **int**|  | [optional] [default to 50]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**ObjectsRelations**](ObjectsRelations.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The objects related to an object, outgoing and reverse, with the kind of relation (common, embed, link, attribute). |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **objects_relations_add**
> ObjectsDraftRelations objects_relations_add(object_id, version, objects_relations_add_request)

Relates objects to the requester's own draft (common relations), as Add related objects of the edit form; the object itself and relations it has already are skipped.

Optional: part of the feature set objects; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.objects_draft_relations import ObjectsDraftRelations
from exponentialcms_client.models.objects_relations_add_request import ObjectsRelationsAddRequest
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
    api_instance = exponentialcms_client.ObjectsApi(api_client)
    object_id = 56 # int | 
    version = 56 # int | 
    objects_relations_add_request = exponentialcms_client.ObjectsRelationsAddRequest() # ObjectsRelationsAddRequest | 

    try:
        # Relates objects to the requester's own draft (common relations), as Add related objects of the edit form; the object itself and relations it has already are skipped.
        api_response = api_instance.objects_relations_add(object_id, version, objects_relations_add_request)
        print("The response of ObjectsApi->objects_relations_add:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ObjectsApi->objects_relations_add: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **version** | **int**|  | 
 **objects_relations_add_request** | [**ObjectsRelationsAddRequest**](ObjectsRelationsAddRequest.md)|  | 

### Return type

[**ObjectsDraftRelations**](ObjectsDraftRelations.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Relates objects to the requester&#39;s own draft (common relations), as Add related objects of the edit form; the object itself and relations it has already are skipped. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: not_a_draft. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **objects_relations_remove**
> ObjectsDraftRelations objects_relations_remove(object_id, version, objects_relations_remove_request)

Takes common relations off the requester's own draft, as Remove of the edit form's related objects; relations from the fields (embed, link, attribute) stay.

Optional: part of the feature set objects; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.objects_draft_relations import ObjectsDraftRelations
from exponentialcms_client.models.objects_relations_remove_request import ObjectsRelationsRemoveRequest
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
    api_instance = exponentialcms_client.ObjectsApi(api_client)
    object_id = 56 # int | 
    version = 56 # int | 
    objects_relations_remove_request = exponentialcms_client.ObjectsRelationsRemoveRequest() # ObjectsRelationsRemoveRequest | 

    try:
        # Takes common relations off the requester's own draft, as Remove of the edit form's related objects; relations from the fields (embed, link, attribute) stay.
        api_response = api_instance.objects_relations_remove(object_id, version, objects_relations_remove_request)
        print("The response of ObjectsApi->objects_relations_remove:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ObjectsApi->objects_relations_remove: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **version** | **int**|  | 
 **objects_relations_remove_request** | [**ObjectsRelationsRemoveRequest**](ObjectsRelationsRemoveRequest.md)|  | 

### Return type

[**ObjectsDraftRelations**](ObjectsDraftRelations.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Takes common relations off the requester&#39;s own draft, as Remove of the edit form&#39;s related objects; relations from the fields (embed, link, attribute) stay. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: not_a_draft. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **objects_sections**
> ObjectsSections objects_sections(if_none_match=if_none_match)

The sections of the installation.

Optional: part of the feature set objects; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.objects_sections import ObjectsSections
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
    api_instance = exponentialcms_client.ObjectsApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The sections of the installation.
        api_response = api_instance.objects_sections(if_none_match=if_none_match)
        print("The response of ObjectsApi->objects_sections:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ObjectsApi->objects_sections: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**ObjectsSections**](ObjectsSections.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The sections of the installation. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **objects_sections_assign**
> ObjectsSectionAssigned objects_sections_assign(section_id, objects_sections_assign_request)

Gives a section to the object of a node and, by scope, the objects below it, as the page section/assign does.

Optional: part of the feature set objects; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.objects_section_assigned import ObjectsSectionAssigned
from exponentialcms_client.models.objects_sections_assign_request import ObjectsSectionsAssignRequest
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
    api_instance = exponentialcms_client.ObjectsApi(api_client)
    section_id = 56 # int | 
    objects_sections_assign_request = exponentialcms_client.ObjectsSectionsAssignRequest() # ObjectsSectionsAssignRequest | 

    try:
        # Gives a section to the object of a node and, by scope, the objects below it, as the page section/assign does.
        api_response = api_instance.objects_sections_assign(section_id, objects_sections_assign_request)
        print("The response of ObjectsApi->objects_sections_assign:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ObjectsApi->objects_sections_assign: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **section_id** | **int**|  | 
 **objects_sections_assign_request** | [**ObjectsSectionsAssignRequest**](ObjectsSectionsAssignRequest.md)|  | 

### Return type

[**ObjectsSectionAssigned**](ObjectsSectionAssigned.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Gives a section to the object of a node and, by scope, the objects below it, as the page section/assign does. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: use_content_job. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **objects_states**
> ObjectsStates objects_states(object_id, if_none_match=if_none_match)

The object's state in each state group.

Optional: part of the feature set objects; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.objects_states import ObjectsStates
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
    api_instance = exponentialcms_client.ObjectsApi(api_client)
    object_id = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The object's state in each state group.
        api_response = api_instance.objects_states(object_id, if_none_match=if_none_match)
        print("The response of ObjectsApi->objects_states:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ObjectsApi->objects_states: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**ObjectsStates**](ObjectsStates.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The object&#39;s state in each state group. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **objects_states_set**
> ObjectsStatesSet objects_states_set(object_id, objects_states_set_request)

Sets states of an object as the page state/assign does: group/state identifiers, one per group, each one the requester may assign.

Optional: part of the feature set objects; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.objects_states_set import ObjectsStatesSet
from exponentialcms_client.models.objects_states_set_request import ObjectsStatesSetRequest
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
    api_instance = exponentialcms_client.ObjectsApi(api_client)
    object_id = 56 # int | 
    objects_states_set_request = exponentialcms_client.ObjectsStatesSetRequest() # ObjectsStatesSetRequest | 

    try:
        # Sets states of an object as the page state/assign does: group/state identifiers, one per group, each one the requester may assign.
        api_response = api_instance.objects_states_set(object_id, objects_states_set_request)
        print("The response of ObjectsApi->objects_states_set:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ObjectsApi->objects_states_set: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **objects_states_set_request** | [**ObjectsStatesSetRequest**](ObjectsStatesSetRequest.md)|  | 

### Return type

[**ObjectsStatesSet**](ObjectsStatesSet.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Sets states of an object as the page state/assign does: group/state identifiers, one per group, each one the requester may assign. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **objects_trash**
> ObjectsTrash objects_trash(q=q, limit=limit, offset=offset, if_none_match=if_none_match)

The trash, newest first, by words in the name.

Optional: part of the feature set objects; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.objects_trash import ObjectsTrash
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
    api_instance = exponentialcms_client.ObjectsApi(api_client)
    q = 'q_example' # str |  (optional)
    limit = 25 # int |  (optional) (default to 25)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The trash, newest first, by words in the name.
        api_response = api_instance.objects_trash(q=q, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of ObjectsApi->objects_trash:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ObjectsApi->objects_trash: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional] 
 **limit** | **int**|  | [optional] [default to 25]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**ObjectsTrash**](ObjectsTrash.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The trash, newest first, by words in the name. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **objects_trash_purge**
> ObjectsPurged objects_trash_purge(objects_trash_purge_request)

Purges objects of the trash for good, as Remove on the trash page does; an id not in the trash is skipped, never touched.

Optional: part of the feature set objects; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.objects_purged import ObjectsPurged
from exponentialcms_client.models.objects_trash_purge_request import ObjectsTrashPurgeRequest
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
    api_instance = exponentialcms_client.ObjectsApi(api_client)
    objects_trash_purge_request = exponentialcms_client.ObjectsTrashPurgeRequest() # ObjectsTrashPurgeRequest | 

    try:
        # Purges objects of the trash for good, as Remove on the trash page does; an id not in the trash is skipped, never touched.
        api_response = api_instance.objects_trash_purge(objects_trash_purge_request)
        print("The response of ObjectsApi->objects_trash_purge:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ObjectsApi->objects_trash_purge: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **objects_trash_purge_request** | [**ObjectsTrashPurgeRequest**](ObjectsTrashPurgeRequest.md)|  | 

### Return type

[**ObjectsPurged**](ObjectsPurged.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Purges objects of the trash for good, as Remove on the trash page does; an id not in the trash is skipped, never touched. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **objects_trash_restore**
> ObjectsRestored objects_trash_restore(object_id, objects_trash_restore_request=objects_trash_restore_request)

Restores an object of the trash below its original parent, or below parentNodeId, as the page content/restore does.

Optional: part of the feature set objects; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.objects_restored import ObjectsRestored
from exponentialcms_client.models.objects_trash_restore_request import ObjectsTrashRestoreRequest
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
    api_instance = exponentialcms_client.ObjectsApi(api_client)
    object_id = 56 # int | 
    objects_trash_restore_request = exponentialcms_client.ObjectsTrashRestoreRequest() # ObjectsTrashRestoreRequest |  (optional)

    try:
        # Restores an object of the trash below its original parent, or below parentNodeId, as the page content/restore does.
        api_response = api_instance.objects_trash_restore(object_id, objects_trash_restore_request=objects_trash_restore_request)
        print("The response of ObjectsApi->objects_trash_restore:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ObjectsApi->objects_trash_restore: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_id** | **int**|  | 
 **objects_trash_restore_request** | [**ObjectsTrashRestoreRequest**](ObjectsTrashRestoreRequest.md)|  | [optional] 

### Return type

[**ObjectsRestored**](ObjectsRestored.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Restores an object of the trash below its original parent, or below parentNodeId, as the page content/restore does. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | A problem: forbidden, insufficient_scope. |  -  |
**404** | A problem: not_found. |  -  |
**409** | A problem: original_location_gone. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

