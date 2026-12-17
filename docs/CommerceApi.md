# exponentialcms_client.CommerceApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**commerce_basket_add**](CommerceApi.md#commerce_basket_add) | **POST** /commerce/basket/lines | Puts a product into the basket, with its options, as the shop&#39;s add-to-basket does (workflows included).
[**commerce_basket_create**](CommerceApi.md#commerce_basket_create) | **POST** /commerce/basket | A basket: for an anonymous client a new one with its token (send it back in X-Exponential-Basket); for a signed-in user theirs.
[**commerce_basket_get**](CommerceApi.md#commerce_basket_get) | **GET** /commerce/basket | The basket with its lines, VAT per rate, shipping and totals.
[**commerce_basket_remove**](CommerceApi.md#commerce_basket_remove) | **DELETE** /commerce/basket/lines/{lineId} | Removes a line.
[**commerce_basket_update**](CommerceApi.md#commerce_basket_update) | **PATCH** /commerce/basket/lines/{lineId} | Sets the quantity of a line (0 removes it), or its options (the line is put in again with them).
[**commerce_checkout_cancel**](CommerceApi.md#commerce_checkout_cancel) | **POST** /commerce/checkout/cancel | Drops the temporary order: the basket is the buyer&#39;s again.
[**commerce_checkout_confirm**](CommerceApi.md#commerce_checkout_confirm) | **POST** /commerce/checkout/confirm | Runs the shop&#39;s checkout of the temporary order: the order completes, or the payment gateway takes over and completes it on its callback.
[**commerce_checkout_start**](CommerceApi.md#commerce_checkout_start) | **POST** /commerce/checkout | Makes the temporary order of the basket with the buyer&#39;s account and address, and the shop&#39;s confirm step (shipping, discounts): nothing is charged.
[**commerce_order**](CommerceApi.md#commerce_order) | **GET** /commerce/orders/{orderId} | One of the requester&#39;s orders with its lines, extra items and status history.
[**commerce_orders**](CommerceApi.md#commerce_orders) | **GET** /commerce/orders | The requester&#39;s orders, newest first (archived ones too).
[**commerce_product**](CommerceApi.md#commerce_product) | **GET** /commerce/products/{nodeId} | One product with its price, fields and the options a buyer chooses.
[**commerce_products**](CommerceApi.md#commerce_products) | **GET** /commerce/products | Products below a node (all products by default), by name or newest first, or by words in name, number and description.
[**commerce_wishlist_add**](CommerceApi.md#commerce_wishlist_add) | **POST** /commerce/wishlist/items | Puts a product on the wish list (once).
[**commerce_wishlist_get**](CommerceApi.md#commerce_wishlist_get) | **GET** /commerce/wishlist | The requester&#39;s wish list with the products&#39; prices now.
[**commerce_wishlist_remove**](CommerceApi.md#commerce_wishlist_remove) | **DELETE** /commerce/wishlist/items/{itemId} | Takes an item off the wish list.


# **commerce_basket_add**
> CommerceBasket commerce_basket_add(commerce_basket_add_request)

Puts a product into the basket, with its options, as the shop's add-to-basket does (workflows included).

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_basket import CommerceBasket
from exponentialcms_client.models.commerce_basket_add_request import CommerceBasketAddRequest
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    commerce_basket_add_request = exponentialcms_client.CommerceBasketAddRequest() # CommerceBasketAddRequest | 

    try:
        # Puts a product into the basket, with its options, as the shop's add-to-basket does (workflows included).
        api_response = api_instance.commerce_basket_add(commerce_basket_add_request)
        print("The response of CommerceApi->commerce_basket_add:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_basket_add: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **commerce_basket_add_request** | [**CommerceBasketAddRequest**](CommerceBasketAddRequest.md)|  | 

### Return type

[**CommerceBasket**](CommerceBasket.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Puts a product into the basket, with its options, as the shop&#39;s add-to-basket does (workflows included). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: basket_token_invalid, basket_token_required, unauthorized. |  -  |
**403** | A problem: form_token, forbidden, insufficient_scope. |  -  |
**404** | A problem: basket_gone, not_found. |  -  |
**409** | A problem: checkout_running. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**500** | A problem: internal, contract_violation. |  -  |
**503** | A problem: unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_basket_create**
> CommerceBasket commerce_basket_create()

A basket: for an anonymous client a new one with its token (send it back in X-Exponential-Basket); for a signed-in user theirs.

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_basket import CommerceBasket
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
    api_instance = exponentialcms_client.CommerceApi(api_client)

    try:
        # A basket: for an anonymous client a new one with its token (send it back in X-Exponential-Basket); for a signed-in user theirs.
        api_response = api_instance.commerce_basket_create()
        print("The response of CommerceApi->commerce_basket_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_basket_create: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**CommerceBasket**](CommerceBasket.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A basket: for an anonymous client a new one with its token (send it back in X-Exponential-Basket); for a signed-in user theirs. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: basket_token_invalid, unauthorized. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**503** | A problem: unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_basket_get**
> CommerceBasket commerce_basket_get(if_none_match=if_none_match)

The basket with its lines, VAT per rate, shipping and totals.

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_basket import CommerceBasket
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The basket with its lines, VAT per rate, shipping and totals.
        api_response = api_instance.commerce_basket_get(if_none_match=if_none_match)
        print("The response of CommerceApi->commerce_basket_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_basket_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**CommerceBasket**](CommerceBasket.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The basket with its lines, VAT per rate, shipping and totals. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: basket_token_invalid, unauthorized. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: basket_gone, not_found. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**503** | A problem: unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_basket_remove**
> CommerceBasket commerce_basket_remove(line_id)

Removes a line.

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_basket import CommerceBasket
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    line_id = 56 # int | 

    try:
        # Removes a line.
        api_response = api_instance.commerce_basket_remove(line_id)
        print("The response of CommerceApi->commerce_basket_remove:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_basket_remove: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **line_id** | **int**|  | 

### Return type

[**CommerceBasket**](CommerceBasket.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Removes a line. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: basket_token_invalid, basket_token_required, unauthorized. |  -  |
**403** | A problem: form_token, forbidden, insufficient_scope. |  -  |
**404** | A problem: basket_gone, not_found. |  -  |
**409** | A problem: checkout_running. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**503** | A problem: unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_basket_update**
> CommerceBasket commerce_basket_update(line_id, commerce_basket_update_request=commerce_basket_update_request)

Sets the quantity of a line (0 removes it), or its options (the line is put in again with them).

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_basket import CommerceBasket
from exponentialcms_client.models.commerce_basket_update_request import CommerceBasketUpdateRequest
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    line_id = 56 # int | 
    commerce_basket_update_request = exponentialcms_client.CommerceBasketUpdateRequest() # CommerceBasketUpdateRequest |  (optional)

    try:
        # Sets the quantity of a line (0 removes it), or its options (the line is put in again with them).
        api_response = api_instance.commerce_basket_update(line_id, commerce_basket_update_request=commerce_basket_update_request)
        print("The response of CommerceApi->commerce_basket_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_basket_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **line_id** | **int**|  | 
 **commerce_basket_update_request** | [**CommerceBasketUpdateRequest**](CommerceBasketUpdateRequest.md)|  | [optional] 

### Return type

[**CommerceBasket**](CommerceBasket.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Sets the quantity of a line (0 removes it), or its options (the line is put in again with them). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: basket_token_invalid, basket_token_required, unauthorized. |  -  |
**403** | A problem: form_token, forbidden, insufficient_scope. |  -  |
**404** | A problem: basket_gone, not_found. |  -  |
**409** | A problem: checkout_running, conflict. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**500** | A problem: internal, contract_violation. |  -  |
**503** | A problem: unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_checkout_cancel**
> CommerceBasket commerce_checkout_cancel()

Drops the temporary order: the basket is the buyer's again.

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_basket import CommerceBasket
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
    api_instance = exponentialcms_client.CommerceApi(api_client)

    try:
        # Drops the temporary order: the basket is the buyer's again.
        api_response = api_instance.commerce_checkout_cancel()
        print("The response of CommerceApi->commerce_checkout_cancel:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_checkout_cancel: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**CommerceBasket**](CommerceBasket.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Drops the temporary order: the basket is the buyer&#39;s again. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: basket_token_invalid, basket_token_required, unauthorized. |  -  |
**403** | A problem: form_token, forbidden, insufficient_scope. |  -  |
**404** | A problem: basket_gone, not_found. |  -  |
**409** | A problem: no_checkout. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**503** | A problem: unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_checkout_confirm**
> CommerceCheckout commerce_checkout_confirm()

Runs the shop's checkout of the temporary order: the order completes, or the payment gateway takes over and completes it on its callback.

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_checkout import CommerceCheckout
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
    api_instance = exponentialcms_client.CommerceApi(api_client)

    try:
        # Runs the shop's checkout of the temporary order: the order completes, or the payment gateway takes over and completes it on its callback.
        api_response = api_instance.commerce_checkout_confirm()
        print("The response of CommerceApi->commerce_checkout_confirm:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_checkout_confirm: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**CommerceCheckout**](CommerceCheckout.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Runs the shop&#39;s checkout of the temporary order: the order completes, or the payment gateway takes over and completes it on its callback. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: basket_token_invalid, basket_token_required, unauthorized. |  -  |
**403** | A problem: form_token, forbidden, insufficient_scope. |  -  |
**404** | A problem: basket_gone, not_found. |  -  |
**409** | A problem: no_checkout. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**500** | A problem: internal, contract_violation. |  -  |
**503** | A problem: unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_checkout_start**
> CommerceCheckout commerce_checkout_start(commerce_checkout_start_request)

Makes the temporary order of the basket with the buyer's account and address, and the shop's confirm step (shipping, discounts): nothing is charged.

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_checkout import CommerceCheckout
from exponentialcms_client.models.commerce_checkout_start_request import CommerceCheckoutStartRequest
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    commerce_checkout_start_request = exponentialcms_client.CommerceCheckoutStartRequest() # CommerceCheckoutStartRequest | 

    try:
        # Makes the temporary order of the basket with the buyer's account and address, and the shop's confirm step (shipping, discounts): nothing is charged.
        api_response = api_instance.commerce_checkout_start(commerce_checkout_start_request)
        print("The response of CommerceApi->commerce_checkout_start:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_checkout_start: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **commerce_checkout_start_request** | [**CommerceCheckoutStartRequest**](CommerceCheckoutStartRequest.md)|  | 

### Return type

[**CommerceCheckout**](CommerceCheckout.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Makes the temporary order of the basket with the buyer&#39;s account and address, and the shop&#39;s confirm step (shipping, discounts): nothing is charged. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: basket_token_invalid, basket_token_required, sign_in_required, unauthorized. |  -  |
**403** | A problem: form_token, forbidden, insufficient_scope. |  -  |
**404** | A problem: basket_gone, not_found. |  -  |
**409** | A problem: basket_empty. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |
**503** | A problem: unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_order**
> CommerceOrderDetail commerce_order(order_id, if_none_match=if_none_match)

One of the requester's orders with its lines, extra items and status history.

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_order_detail import CommerceOrderDetail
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    order_id = 56 # int | 
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # One of the requester's orders with its lines, extra items and status history.
        api_response = api_instance.commerce_order(order_id, if_none_match=if_none_match)
        print("The response of CommerceApi->commerce_order:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_order: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **order_id** | **int**|  | 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**CommerceOrderDetail**](CommerceOrderDetail.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One of the requester&#39;s orders with its lines, extra items and status history. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: unauthorized. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: not_found. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_orders**
> CommerceOrders commerce_orders(limit=limit, offset=offset, if_none_match=if_none_match)

The requester's orders, newest first (archived ones too).

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_orders import CommerceOrders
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    limit = 25 # int |  (optional) (default to 25)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The requester's orders, newest first (archived ones too).
        api_response = api_instance.commerce_orders(limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of CommerceApi->commerce_orders:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_orders: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 25]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**CommerceOrders**](CommerceOrders.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The requester&#39;s orders, newest first (archived ones too). |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: unauthorized. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_product**
> CommerceProductDetail commerce_product(node_id, currency=currency, if_none_match=if_none_match)

One product with its price, fields and the options a buyer chooses.

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_product_detail import CommerceProductDetail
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    node_id = 56 # int | 
    currency = 'currency_example' # str | Also the price in this currency (ISO 4217), by the currency table. (optional)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # One product with its price, fields and the options a buyer chooses.
        api_response = api_instance.commerce_product(node_id, currency=currency, if_none_match=if_none_match)
        print("The response of CommerceApi->commerce_product:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_product: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **node_id** | **int**|  | 
 **currency** | **str**| Also the price in this currency (ISO 4217), by the currency table. | [optional] 
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**CommerceProductDetail**](CommerceProductDetail.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One product with its price, fields and the options a buyer chooses. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: not_found. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_products**
> CommerceProducts commerce_products(parent_node_id=parent_node_id, q=q, sort=sort, currency=currency, limit=limit, offset=offset, if_none_match=if_none_match)

Products below a node (all products by default), by name or newest first, or by words in name, number and description.

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_products import CommerceProducts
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    parent_node_id = 1 # int |  (optional) (default to 1)
    q = 'q_example' # str |  (optional)
    sort = name # str |  (optional) (default to name)
    currency = 'currency_example' # str | Also the price in this currency (ISO 4217), by the currency table. (optional)
    limit = 25 # int |  (optional) (default to 25)
    offset = 0 # int |  (optional) (default to 0)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # Products below a node (all products by default), by name or newest first, or by words in name, number and description.
        api_response = api_instance.commerce_products(parent_node_id=parent_node_id, q=q, sort=sort, currency=currency, limit=limit, offset=offset, if_none_match=if_none_match)
        print("The response of CommerceApi->commerce_products:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_products: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **parent_node_id** | **int**|  | [optional] [default to 1]
 **q** | **str**|  | [optional] 
 **sort** | **str**|  | [optional] [default to name]
 **currency** | **str**| Also the price in this currency (ISO 4217), by the currency table. | [optional] 
 **limit** | **int**|  | [optional] [default to 25]
 **offset** | **int**|  | [optional] [default to 0]
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**CommerceProducts**](CommerceProducts.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Products below a node (all products by default), by name or newest first, or by words in name, number and description. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | The key or token is not valid. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: not_found. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_wishlist_add**
> CommerceWishlist commerce_wishlist_add(commerce_wishlist_add_request)

Puts a product on the wish list (once).

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_wishlist import CommerceWishlist
from exponentialcms_client.models.commerce_wishlist_add_request import CommerceWishlistAddRequest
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    commerce_wishlist_add_request = exponentialcms_client.CommerceWishlistAddRequest() # CommerceWishlistAddRequest | 

    try:
        # Puts a product on the wish list (once).
        api_response = api_instance.commerce_wishlist_add(commerce_wishlist_add_request)
        print("The response of CommerceApi->commerce_wishlist_add:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_wishlist_add: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **commerce_wishlist_add_request** | [**CommerceWishlistAddRequest**](CommerceWishlistAddRequest.md)|  | 

### Return type

[**CommerceWishlist**](CommerceWishlist.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Puts a product on the wish list (once). |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: unauthorized. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: not_found. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_wishlist_get**
> CommerceWishlist commerce_wishlist_get(if_none_match=if_none_match)

The requester's wish list with the products' prices now.

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_wishlist import CommerceWishlist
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    if_none_match = 'if_none_match_example' # str | The ETag of an answer the client has: 304 when it is still current. (optional)

    try:
        # The requester's wish list with the products' prices now.
        api_response = api_instance.commerce_wishlist_get(if_none_match=if_none_match)
        print("The response of CommerceApi->commerce_wishlist_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_wishlist_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **if_none_match** | **str**| The ETag of an answer the client has: 304 when it is still current. | [optional] 

### Return type

[**CommerceWishlist**](CommerceWishlist.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The requester&#39;s wish list with the products&#39; prices now. |  * X-Exponential-Schema -  <br>  |
**304** | Not modified: the ETag of If-None-Match is current. |  -  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: unauthorized. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | Not there, or not readable by this user. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerce_wishlist_remove**
> CommerceWishlist commerce_wishlist_remove(item_id)

Takes an item off the wish list.

Optional: part of the feature set commerce; a site that has not switched it on (rest.ini [ApiOperationSettings] EnabledSetList[]) answers 404.

### Example

* Bearer Authentication (bearer):

```python
import exponentialcms_client
from exponentialcms_client.models.commerce_wishlist import CommerceWishlist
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
    api_instance = exponentialcms_client.CommerceApi(api_client)
    item_id = 56 # int | 

    try:
        # Takes an item off the wish list.
        api_response = api_instance.commerce_wishlist_remove(item_id)
        print("The response of CommerceApi->commerce_wishlist_remove:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CommerceApi->commerce_wishlist_remove: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **item_id** | **int**|  | 

### Return type

[**CommerceWishlist**](CommerceWishlist.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Takes an item off the wish list. |  * X-Exponential-Schema -  <br>  |
**400** | A parameter is not valid. |  -  |
**401** | A problem: unauthorized. |  -  |
**403** | Not allowed for this user. |  -  |
**404** | A problem: not_found. |  -  |
**422** | A problem: invalid. |  -  |
**429** | Over the rate limit; see Retry-After. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

