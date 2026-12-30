# cybrid_api_bank.ExternalWalletGroupsBankApi

All URIs are relative to *https://bank.sandbox.cybrid.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_external_wallet_group**](ExternalWalletGroupsBankApi.md#create_external_wallet_group) | **POST** /api/external_wallet_groups | Create ExternalWalletGroup
[**get_external_wallet_group**](ExternalWalletGroupsBankApi.md#get_external_wallet_group) | **GET** /api/external_wallet_groups/{external_wallet_group_guid} | Get External Wallet Group
[**list_external_wallet_groups**](ExternalWalletGroupsBankApi.md#list_external_wallet_groups) | **GET** /api/external_wallet_groups | Get external wallet groups list


# **create_external_wallet_group**
> ExternalWalletGroup create_external_wallet_group(post_external_wallet_group)

Create ExternalWalletGroup

Create an ExternalWalletGroup.  ## External wallet group creation  An external wallet group holds a customer's non-custodial external wallets at a provider. The request names the customer; the group is returned in the `storing` state.  ## State  | State | Description | |-------|-------------| | storing | The Platform is storing the external wallet group | | pending | The Platform is waiting for the wallet owner to enrol | | completed | The wallet owner has enrolled | | failed | The group did not complete | | deleting | The Platform is deleting the external wallet group | | deleted | The Platform has deleted the external wallet group |  ## Failure Codes  | Code | Description | |-------|-------------| | enrolment_expired | The enrolment window ended before the wallet owner enrolled |  An external wallet is created under a `completed` group by naming the group when the wallet is created.  It returns 501 while external wallet groups are not enabled for the bank.  Required scope: **external_wallet_groups:execute**

### Example

* Bearer (JWT) Authentication (BearerAuth):
* OAuth Authentication (oauth2):

```python
import time
import cybrid_api_bank
from cybrid_api_bank.api import external_wallet_groups_bank_api
from cybrid_api_bank.model.external_wallet_group import ExternalWalletGroup
from cybrid_api_bank.model.error_response import ErrorResponse
from cybrid_api_bank.model.post_external_wallet_group import PostExternalWalletGroup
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
    api_instance = external_wallet_groups_bank_api.ExternalWalletGroupsBankApi(api_client)
    post_external_wallet_group = PostExternalWalletGroup(
        customer_guid="customer_guid_example",
        account_type="non_custodial_external_wallets",
        account_kind="coinbase_smart_account",
    ) # PostExternalWalletGroup | 
    idempotency_key = IdempotencyKey("0") # str | A unique key, such as a UUID, that identifies this request and any retries of it. (optional)

    # example passing only required values which don't have defaults set
    try:
        # Create ExternalWalletGroup
        api_response = api_instance.create_external_wallet_group(post_external_wallet_group)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling ExternalWalletGroupsBankApi->create_external_wallet_group: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create ExternalWalletGroup
        api_response = api_instance.create_external_wallet_group(post_external_wallet_group, idempotency_key=idempotency_key)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling ExternalWalletGroupsBankApi->create_external_wallet_group: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **post_external_wallet_group** | [**PostExternalWalletGroup**](PostExternalWalletGroup.md)|  |
 **idempotency_key** | **str**| A unique key, such as a UUID, that identifies this request and any retries of it. | [optional]

### Return type

[**ExternalWalletGroup**](ExternalWalletGroup.md)

### Authorization

[BearerAuth](../README.md#BearerAuth), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | ExternalWalletGroup created |  * Idempotency-Replayed -  <br>  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**409** | Conflict |  -  |
**422** | Unprocessable Content |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_external_wallet_group**
> ExternalWalletGroup get_external_wallet_group(external_wallet_group_guid)

Get External Wallet Group

Retrieves an external wallet group. It returns 501 while external wallet groups are not enabled for the bank.  Required scope: **external_wallet_groups:read**

### Example

* Bearer (JWT) Authentication (BearerAuth):
* OAuth Authentication (oauth2):

```python
import time
import cybrid_api_bank
from cybrid_api_bank.api import external_wallet_groups_bank_api
from cybrid_api_bank.model.external_wallet_group import ExternalWalletGroup
from cybrid_api_bank.model.error_response import ErrorResponse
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
    api_instance = external_wallet_groups_bank_api.ExternalWalletGroupsBankApi(api_client)
    external_wallet_group_guid = "external_wallet_group_guid_example" # str | Identifier for the external wallet group.

    # example passing only required values which don't have defaults set
    try:
        # Get External Wallet Group
        api_response = api_instance.get_external_wallet_group(external_wallet_group_guid)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling ExternalWalletGroupsBankApi->get_external_wallet_group: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **external_wallet_group_guid** | **str**| Identifier for the external wallet group. |

### Return type

[**ExternalWalletGroup**](ExternalWalletGroup.md)

### Authorization

[BearerAuth](../README.md#BearerAuth), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | External wallet group found |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_external_wallet_groups**
> ExternalWalletGroupList list_external_wallet_groups()

Get external wallet groups list

Retrieves a listing of external wallet groups. Records are sorted by creation date in descending order. It returns 501 while external wallet groups are not enabled for the bank.  Required scope: **external_wallet_groups:read**

### Example

* Bearer (JWT) Authentication (BearerAuth):
* OAuth Authentication (oauth2):

```python
import time
import cybrid_api_bank
from cybrid_api_bank.api import external_wallet_groups_bank_api
from cybrid_api_bank.model.error_response import ErrorResponse
from cybrid_api_bank.model.external_wallet_group_list import ExternalWalletGroupList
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
    api_instance = external_wallet_groups_bank_api.ExternalWalletGroupsBankApi(api_client)
    page = ListRequestPage(0) # int | The page index to retrieve. (optional)
    per_page = ListRequestPerPage(1) # int | The number of entities per page to return. (optional)
    guid = "guid_example" # str | Comma separated external_wallet_group_guids to list external wallet groups for. (optional)
    customer_guid = "customer_guid_example" # str | Comma separated customer_guids to list external wallet groups for. (optional)
    state = "state_example" # str | Comma separated states to list external wallet groups for. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Get external wallet groups list
        api_response = api_instance.list_external_wallet_groups(page=page, per_page=per_page, guid=guid, customer_guid=customer_guid, state=state)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling ExternalWalletGroupsBankApi->list_external_wallet_groups: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| The page index to retrieve. | [optional]
 **per_page** | **int**| The number of entities per page to return. | [optional]
 **guid** | **str**| Comma separated external_wallet_group_guids to list external wallet groups for. | [optional]
 **customer_guid** | **str**| Comma separated customer_guids to list external wallet groups for. | [optional]
 **state** | **str**| Comma separated states to list external wallet groups for. | [optional]

### Return type

[**ExternalWalletGroupList**](ExternalWalletGroupList.md)

### Authorization

[BearerAuth](../README.md#BearerAuth), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Get list of external wallet groups |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

