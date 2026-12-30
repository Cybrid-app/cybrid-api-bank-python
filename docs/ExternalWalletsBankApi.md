# cybrid_api_bank.ExternalWalletsBankApi

All URIs are relative to *https://bank.sandbox.cybrid.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_external_wallet**](ExternalWalletsBankApi.md#create_external_wallet) | **POST** /api/external_wallets | Create ExternalWallet
[**delete_external_wallet**](ExternalWalletsBankApi.md#delete_external_wallet) | **DELETE** /api/external_wallets/{external_wallet_guid} | Delete External Wallet
[**get_external_wallet**](ExternalWalletsBankApi.md#get_external_wallet) | **GET** /api/external_wallets/{external_wallet_guid} | Get External Wallet
[**list_external_wallets**](ExternalWalletsBankApi.md#list_external_wallets) | **GET** /api/external_wallets | Get external wallets list
[**update_external_wallet**](ExternalWalletsBankApi.md#update_external_wallet) | **PATCH** /api/external_wallets/{external_wallet_guid} | Patch External Wallet


# **create_external_wallet**
> ExternalWallet create_external_wallet(post_external_wallet)

Create ExternalWallet

Create an ExternalWallet.  ## Wallet creation  External Wallets can be created for a Bank or a Customer.  To create a wallet for your Bank, omit the `customer_guid` parameter in the request body. To create a wallet for your Customers, include the `customer_guid` parameter in the request body.  ## State  | State | Description | |-------|-------------| | storing | The Platform is storing the external wallet details in our private store | | pending | The Platform is waiting for the external wallet to be created | | reviewing | The Platform is reviewing the external wallet for compliance | | completed | The Platform has created the external wallet | | failed | The Platform was not able to successfully create the external wallet | | deleting | The Platform is deleting the external wallet | | deleted | The Platform has deleted the external wallet |  ## Failure Codes  | Code | Description | |-------|-------------| | invalid_address | The provided wallet address is invalid | | prohibited_address | The provided wallet address failed screening |    External wallets can be added to the bank by leaving the customer_guid blank. External wallets added to the bank can be used by any customer of the bank.  External wallets can also be added to a specific customer by providing the customer_guid. External wallets added to a customer can only be used by that customer.  Required scope: **external_wallets:execute**

### Example

* Bearer (JWT) Authentication (BearerAuth):
* OAuth Authentication (oauth2):

```python
import time
import cybrid_api_bank
from cybrid_api_bank.api import external_wallets_bank_api
from cybrid_api_bank.model.post_external_wallet import PostExternalWallet
from cybrid_api_bank.model.error_response import ErrorResponse
from cybrid_api_bank.model.external_wallet import ExternalWallet
from pprint import pprint
# Defining the host is optional and defaults to https://bank.sandbox.cybrid.app
# See configuration.py for a list of all supported configuration parameters.
configuration = cybrid_api_bank.Configuration(
    host = "https://bank.sandbox.cybrid.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): BearerAuth
configuration = cybrid_api_bank.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Configure OAuth2 access token for authorization: oauth2
configuration = cybrid_api_bank.Configuration(
    host = "https://bank.sandbox.cybrid.app"
)
configuration.access_token = 'YOUR_ACCESS_TOKEN'

# Enter a context with an instance of the API client
with cybrid_api_bank.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = external_wallets_bank_api.ExternalWalletsBankApi(api_client)
    post_external_wallet = PostExternalWallet(
        name="name_example",
        customer_guid="customer_guid_example",
        counterparty_guid="counterparty_guid_example",
        asset="asset_example",
        external_wallet_group_guid="external_wallet_group_guid_example",
        address="address_example",
        tag="tag_example",
        expected_behaviours=[
            "force_review",
        ],
        external_id="external_id_example",
    ) # PostExternalWallet | 
    idempotency_key = IdempotencyKey("0") # str | A unique key, such as a UUID, that identifies this request and any retries of it. (optional)

    # example passing only required values which don't have defaults set
    try:
        # Create ExternalWallet
        api_response = api_instance.create_external_wallet(post_external_wallet)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling ExternalWalletsBankApi->create_external_wallet: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create ExternalWallet
        api_response = api_instance.create_external_wallet(post_external_wallet, idempotency_key=idempotency_key)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling ExternalWalletsBankApi->create_external_wallet: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **post_external_wallet** | [**PostExternalWallet**](PostExternalWallet.md)|  |
 **idempotency_key** | **str**| A unique key, such as a UUID, that identifies this request and any retries of it. | [optional]

### Return type

[**ExternalWallet**](ExternalWallet.md)

### Authorization

[BearerAuth](../README.md#BearerAuth), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | ExternalWallet created |  * Idempotency-Replayed -  <br>  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**409** | Conflict |  -  |
**422** | Unprocessable Content |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_external_wallet**
> ExternalWallet delete_external_wallet(external_wallet_guid)

Delete External Wallet

Deletes an external wallet.  Required scope: **external_wallets:execute**

### Example

* Bearer (JWT) Authentication (BearerAuth):
* OAuth Authentication (oauth2):

```python
import time
import cybrid_api_bank
from cybrid_api_bank.api import external_wallets_bank_api
from cybrid_api_bank.model.error_response import ErrorResponse
from cybrid_api_bank.model.external_wallet import ExternalWallet
from pprint import pprint
# Defining the host is optional and defaults to https://bank.sandbox.cybrid.app
# See configuration.py for a list of all supported configuration parameters.
configuration = cybrid_api_bank.Configuration(
    host = "https://bank.sandbox.cybrid.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): BearerAuth
configuration = cybrid_api_bank.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Configure OAuth2 access token for authorization: oauth2
configuration = cybrid_api_bank.Configuration(
    host = "https://bank.sandbox.cybrid.app"
)
configuration.access_token = 'YOUR_ACCESS_TOKEN'

# Enter a context with an instance of the API client
with cybrid_api_bank.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = external_wallets_bank_api.ExternalWalletsBankApi(api_client)
    external_wallet_guid = "external_wallet_guid_example" # str | Identifier for the external wallet.

    # example passing only required values which don't have defaults set
    try:
        # Delete External Wallet
        api_response = api_instance.delete_external_wallet(external_wallet_guid)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling ExternalWalletsBankApi->delete_external_wallet: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **external_wallet_guid** | **str**| Identifier for the external wallet. |

### Return type

[**ExternalWallet**](ExternalWallet.md)

### Authorization

[BearerAuth](../README.md#BearerAuth), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | External wallet deleted |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**422** | Unprocessable Content |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_external_wallet**
> ExternalWallet get_external_wallet(external_wallet_guid)

Get External Wallet

Retrieves an external_wallet.  Required scope: **external_wallets:read**

### Example

* Bearer (JWT) Authentication (BearerAuth):
* OAuth Authentication (oauth2):

```python
import time
import cybrid_api_bank
from cybrid_api_bank.api import external_wallets_bank_api
from cybrid_api_bank.model.error_response import ErrorResponse
from cybrid_api_bank.model.external_wallet import ExternalWallet
from pprint import pprint
# Defining the host is optional and defaults to https://bank.sandbox.cybrid.app
# See configuration.py for a list of all supported configuration parameters.
configuration = cybrid_api_bank.Configuration(
    host = "https://bank.sandbox.cybrid.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): BearerAuth
configuration = cybrid_api_bank.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Configure OAuth2 access token for authorization: oauth2
configuration = cybrid_api_bank.Configuration(
    host = "https://bank.sandbox.cybrid.app"
)
configuration.access_token = 'YOUR_ACCESS_TOKEN'

# Enter a context with an instance of the API client
with cybrid_api_bank.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = external_wallets_bank_api.ExternalWalletsBankApi(api_client)
    external_wallet_guid = "external_wallet_guid_example" # str | Identifier for the external_wallet.

    # example passing only required values which don't have defaults set
    try:
        # Get External Wallet
        api_response = api_instance.get_external_wallet(external_wallet_guid)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling ExternalWalletsBankApi->get_external_wallet: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **external_wallet_guid** | **str**| Identifier for the external_wallet. |

### Return type

[**ExternalWallet**](ExternalWallet.md)

### Authorization

[BearerAuth](../README.md#BearerAuth), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | External wallet found |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_external_wallets**
> ExternalWalletList list_external_wallets()

Get external wallets list

Retrieves a listing of external wallets. Records are sorted by creation date in descending order.  Required scope: **external_wallets:read**

### Example

* Bearer (JWT) Authentication (BearerAuth):
* OAuth Authentication (oauth2):

```python
import time
import cybrid_api_bank
from cybrid_api_bank.api import external_wallets_bank_api
from cybrid_api_bank.model.error_response import ErrorResponse
from cybrid_api_bank.model.external_wallet_list import ExternalWalletList
from pprint import pprint
# Defining the host is optional and defaults to https://bank.sandbox.cybrid.app
# See configuration.py for a list of all supported configuration parameters.
configuration = cybrid_api_bank.Configuration(
    host = "https://bank.sandbox.cybrid.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): BearerAuth
configuration = cybrid_api_bank.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Configure OAuth2 access token for authorization: oauth2
configuration = cybrid_api_bank.Configuration(
    host = "https://bank.sandbox.cybrid.app"
)
configuration.access_token = 'YOUR_ACCESS_TOKEN'

# Enter a context with an instance of the API client
with cybrid_api_bank.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = external_wallets_bank_api.ExternalWalletsBankApi(api_client)
    page = ListRequestPage(0) # int | The page index to retrieve. (optional)
    per_page = ListRequestPerPage(1) # int | The number of entities per page to return. (optional)
    owner = "owner_example" # str | The owner of the entity. (optional)
    guid = "guid_example" # str | Comma separated external_wallet_guids to list external_wallets for. (optional)
    external_id = "external_id_example" # str | Comma separated external_ids to list external wallets for. (optional)
    bank_guid = "bank_guid_example" # str | Comma separated bank_guids to list external_wallets for. (optional)
    customer_guid = "customer_guid_example" # str | Comma separated customer_guids to list external_wallets for. (optional)
    counterparty_guid = "counterparty_guid_example" # str | Comma separated counterparty_guids to list external_wallets for. (optional)
    holder_guid = "holder_guid_example" # str | Comma separated guids of the direct holder (customer, counterparty or bank) to list external_wallets for. A customer guid matches only the external_wallets the customer holds itself, not those of its counterparties. (optional)
    asset = "asset_example" # str | Comma separated assets to list external_wallets for. (optional)
    state = "state_example" # str | Comma separated states to list external_wallets for. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Get external wallets list
        api_response = api_instance.list_external_wallets(page=page, per_page=per_page, owner=owner, guid=guid, external_id=external_id, bank_guid=bank_guid, customer_guid=customer_guid, counterparty_guid=counterparty_guid, holder_guid=holder_guid, asset=asset, state=state)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling ExternalWalletsBankApi->list_external_wallets: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| The page index to retrieve. | [optional]
 **per_page** | **int**| The number of entities per page to return. | [optional]
 **owner** | **str**| The owner of the entity. | [optional]
 **guid** | **str**| Comma separated external_wallet_guids to list external_wallets for. | [optional]
 **external_id** | **str**| Comma separated external_ids to list external wallets for. | [optional]
 **bank_guid** | **str**| Comma separated bank_guids to list external_wallets for. | [optional]
 **customer_guid** | **str**| Comma separated customer_guids to list external_wallets for. | [optional]
 **counterparty_guid** | **str**| Comma separated counterparty_guids to list external_wallets for. | [optional]
 **holder_guid** | **str**| Comma separated guids of the direct holder (customer, counterparty or bank) to list external_wallets for. A customer guid matches only the external_wallets the customer holds itself, not those of its counterparties. | [optional]
 **asset** | **str**| Comma separated assets to list external_wallets for. | [optional]
 **state** | **str**| Comma separated states to list external_wallets for. | [optional]

### Return type

[**ExternalWalletList**](ExternalWalletList.md)

### Authorization

[BearerAuth](../README.md#BearerAuth), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Get list of external_wallets |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_external_wallet**
> ExternalWallet update_external_wallet(external_wallet_guid, patch_external_wallet)

Patch External Wallet

Updates an external_wallet.  Required scope: **external_wallets:write**

### Example

* Bearer (JWT) Authentication (BearerAuth):
* OAuth Authentication (oauth2):

```python
import time
import cybrid_api_bank
from cybrid_api_bank.api import external_wallets_bank_api
from cybrid_api_bank.model.error_response import ErrorResponse
from cybrid_api_bank.model.patch_external_wallet import PatchExternalWallet
from cybrid_api_bank.model.external_wallet import ExternalWallet
from pprint import pprint
# Defining the host is optional and defaults to https://bank.sandbox.cybrid.app
# See configuration.py for a list of all supported configuration parameters.
configuration = cybrid_api_bank.Configuration(
    host = "https://bank.sandbox.cybrid.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): BearerAuth
configuration = cybrid_api_bank.Configuration(
    access_token = 'YOUR_BEARER_TOKEN'
)

# Configure OAuth2 access token for authorization: oauth2
configuration = cybrid_api_bank.Configuration(
    host = "https://bank.sandbox.cybrid.app"
)
configuration.access_token = 'YOUR_ACCESS_TOKEN'

# Enter a context with an instance of the API client
with cybrid_api_bank.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = external_wallets_bank_api.ExternalWalletsBankApi(api_client)
    external_wallet_guid = "external_wallet_guid_example" # str | Identifier for the external_wallet.
    patch_external_wallet = PatchExternalWallet(
        name="name_example",
    ) # PatchExternalWallet | 

    # example passing only required values which don't have defaults set
    try:
        # Patch External Wallet
        api_response = api_instance.update_external_wallet(external_wallet_guid, patch_external_wallet)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling ExternalWalletsBankApi->update_external_wallet: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **external_wallet_guid** | **str**| Identifier for the external_wallet. |
 **patch_external_wallet** | [**PatchExternalWallet**](PatchExternalWallet.md)|  |

### Return type

[**ExternalWallet**](ExternalWallet.md)

### Authorization

[BearerAuth](../README.md#BearerAuth), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | External wallet updated |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

