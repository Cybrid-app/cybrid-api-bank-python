# cybrid_api_bank.TradesBankApi

All URIs are relative to *https://bank.sandbox.cybrid.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_trade**](TradesBankApi.md#create_trade) | **POST** /api/trades | Create Trade
[**get_trade**](TradesBankApi.md#get_trade) | **GET** /api/trades/{trade_guid} | Get Trade
[**list_trades**](TradesBankApi.md#list_trades) | **GET** /api/trades | Get trades list


# **create_trade**
> Trade create_trade(post_trade)

Create Trade

Creates a trade.  After a `409` with `external_id_already_exists`, list trades by `external_id` and check that the customer, symbol, side and amounts match the trade you meant to create before treating it as done. An empty list or a mismatch is a conflict, not a success.  ## State  | State | Description | |-------|-------------| | storing | The Platform is storing the trade details in our private store | | pending | The Platform has stored the trade details and is processing it | | executed | The Platform has processed the trade and needs to settle it | | settling | The Platform has executed the trade and is settling the funds | | cancelled | The Platform has cancelled the trade | | completed | The Platform has successfully completed the trade | | failed | The Platform was not able to successfully complete the trade |  ## Failure codes  | Code | Description | |------|-------------| | non_sufficient_funds | The delivery account does not have enough funds to complete the trade | | unsupported | The trading pair is not supported for this customer | | limit_exceeded | The customer is over the limits that have been set for them for this activity | | daily_limit_exceeded | The customer is over their daily limits for this activity | | weekly_limit_exceeded | The customer is over their weekly limits for this activity | | monthly_limit_exceeded | The customer is over their monthly limits for this activity | | lifetime_limit_exceeded | The customer is over their lifetime limits for this activity | | expired_quote | The quote expired before it could be executed | | market_volatility | The quote could not be executed due to market volatility | | not_filled | The trade could not be filled based on the amounts specified |  Required scope: **trades:execute**

### Example

* Bearer (JWT) Authentication (BearerAuth):
* OAuth Authentication (oauth2):

```python
import time
import cybrid_api_bank
from cybrid_api_bank.api import trades_bank_api
from cybrid_api_bank.model.error_response import ErrorResponse
from cybrid_api_bank.model.trade import Trade
from cybrid_api_bank.model.post_trade import PostTrade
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
    api_instance = trades_bank_api.TradesBankApi(api_client)
    post_trade = PostTrade(
        trade_type="platform",
        quote_guid="quote_guid_example",
        fiat_account_guid="fiat_account_guid_example",
        expected_error="expired_quote",
        labels=[
            "labels_example",
        ],
        external_id="external_id_example",
    ) # PostTrade | 
    idempotency_key = IdempotencyKey("0") # str | A unique key, such as a UUID, that identifies this request and any retries of it. (optional)

    # example passing only required values which don't have defaults set
    try:
        # Create Trade
        api_response = api_instance.create_trade(post_trade)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling TradesBankApi->create_trade: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Create Trade
        api_response = api_instance.create_trade(post_trade, idempotency_key=idempotency_key)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling TradesBankApi->create_trade: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **post_trade** | [**PostTrade**](PostTrade.md)|  |
 **idempotency_key** | **str**| A unique key, such as a UUID, that identifies this request and any retries of it. | [optional]

### Return type

[**Trade**](Trade.md)

### Authorization

[BearerAuth](../README.md#BearerAuth), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Trade created |  * Idempotency-Replayed -  <br>  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**409** | Conflict |  -  |
**422** | Unprocessable Content |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_trade**
> Trade get_trade(trade_guid)

Get Trade

Retrieves a trade.  Required scope: **trades:read**

### Example

* Bearer (JWT) Authentication (BearerAuth):
* OAuth Authentication (oauth2):

```python
import time
import cybrid_api_bank
from cybrid_api_bank.api import trades_bank_api
from cybrid_api_bank.model.error_response import ErrorResponse
from cybrid_api_bank.model.trade import Trade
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
    api_instance = trades_bank_api.TradesBankApi(api_client)
    trade_guid = "trade_guid_example" # str | Identifier for the trade.

    # example passing only required values which don't have defaults set
    try:
        # Get Trade
        api_response = api_instance.get_trade(trade_guid)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling TradesBankApi->get_trade: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **trade_guid** | **str**| Identifier for the trade. |

### Return type

[**Trade**](Trade.md)

### Authorization

[BearerAuth](../README.md#BearerAuth), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | trade found |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_trades**
> TradeList list_trades()

Get trades list

Retrieves a listing of trades. Records are sorted by creation date in descending order.  Required scope: **trades:read**

### Example

* Bearer (JWT) Authentication (BearerAuth):
* OAuth Authentication (oauth2):

```python
import time
import cybrid_api_bank
from cybrid_api_bank.api import trades_bank_api
from cybrid_api_bank.model.error_response import ErrorResponse
from cybrid_api_bank.model.trade_list import TradeList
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
    api_instance = trades_bank_api.TradesBankApi(api_client)
    page = ListRequestPage(0) # int | The page index to retrieve. (optional)
    per_page = ListRequestPerPage(1) # int | The number of entities per page to return. (optional)
    guid = "guid_example" # str | Comma separated trade_guids to list trades for. (optional)
    external_id = "external_id_example" # str | Comma separated external_ids to list trades for. (optional)
    bank_guid = "bank_guid_example" # str | Comma separated bank_guids to list trades for. (optional)
    customer_guid = "customer_guid_example" # str | Comma separated customer_guids to list trades for. (optional)
    account_guid = "account_guid_example" # str | Comma separated account_guids to list trades for. (optional)
    state = "state_example" # str | Comma separated states to list trades for. (optional)
    side = "side_example" # str | Comma separated sides to list trades for. (optional)
    label = "label_example" # str | Comma separated labels to list trades for. (optional)
    created_at_gte = "created_at_gte_example" # str | Created at start date-time inclusive lower bound, ISO8601. (optional)
    created_at_lt = "created_at_lt_example" # str | Created at end date-time exclusive upper bound, ISO8601. (optional)
    updated_at_gte = "updated_at_gte_example" # str | Updated at start date-time inclusive lower bound, ISO8601. (optional)
    updated_at_lt = "updated_at_lt_example" # str | Updated at end date-time exclusive upper bound, ISO8601. (optional)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Get trades list
        api_response = api_instance.list_trades(page=page, per_page=per_page, guid=guid, external_id=external_id, bank_guid=bank_guid, customer_guid=customer_guid, account_guid=account_guid, state=state, side=side, label=label, created_at_gte=created_at_gte, created_at_lt=created_at_lt, updated_at_gte=updated_at_gte, updated_at_lt=updated_at_lt)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling TradesBankApi->list_trades: %s\n" % e)
```


### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| The page index to retrieve. | [optional]
 **per_page** | **int**| The number of entities per page to return. | [optional]
 **guid** | **str**| Comma separated trade_guids to list trades for. | [optional]
 **external_id** | **str**| Comma separated external_ids to list trades for. | [optional]
 **bank_guid** | **str**| Comma separated bank_guids to list trades for. | [optional]
 **customer_guid** | **str**| Comma separated customer_guids to list trades for. | [optional]
 **account_guid** | **str**| Comma separated account_guids to list trades for. | [optional]
 **state** | **str**| Comma separated states to list trades for. | [optional]
 **side** | **str**| Comma separated sides to list trades for. | [optional]
 **label** | **str**| Comma separated labels to list trades for. | [optional]
 **created_at_gte** | **str**| Created at start date-time inclusive lower bound, ISO8601. | [optional]
 **created_at_lt** | **str**| Created at end date-time exclusive upper bound, ISO8601. | [optional]
 **updated_at_gte** | **str**| Updated at start date-time inclusive lower bound, ISO8601. | [optional]
 **updated_at_lt** | **str**| Updated at end date-time exclusive upper bound, ISO8601. | [optional]

### Return type

[**TradeList**](TradeList.md)

### Authorization

[BearerAuth](../README.md#BearerAuth), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | get list of trades |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

