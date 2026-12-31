# cybrid-api-bank-python
# Cybrid API documentation

Welcome to Cybrid, an all-in-one crypto platform that enables you to easily **build** and **launch** white-label crypto products or services.

In these documents, you'll find details on how our REST API operates and generally how our platform functions.

If you're looking for our UI SDK Widgets for Web or Mobile (iOS/Android), generated API clients, or demo applications, head over to our [Github repo](https://github.com/Cybrid-app).

💡 We recommend bookmarking the [Cybrid LinkTree](https://linktr.ee/cybridtechnologies) which contains many helpful links to platform resources.

## Getting Started

This is Cybrid's public interactive API documentation, which allows you to fully test our APIs. If you'd like to use a different tool to exercise our APIs, you can download the [Open API 3.0 yaml](https://docs.cybrid.xyz/reference) for import.

If you're new to our APIs and the Cybrid Platform, follow the below guides to get set up and familiar with the platform:

1. [Introduction](https://docs.cybrid.xyz/docs/introduction)
2. [Platform Overview](https://docs.cybrid.xyz/docs/platform-overview)
3. [Testing with Hosted Web Demo App](https://docs.cybrid.xyz/docs/hosted-demo-app)

In [Getting Started in the Cybrid Sandbox](https://docs.cybrid.xyz/docs/cybrid-sandbox), we walk you through how to use the [Cybrid Sandbox](https://id.sandbox.cybrid.app/) to create a test bank and generate API keys. In [Getting Ready for Trading](https://docs.cybrid.xyz/docs/trade-process), we walk through creating customers, customer identities, accounts, as well as executing quotes and trades.

## Working with the Cybrid Platform

There are two primary ways you can interact with the Cybrid platform:

1. Directly via our RESTful API (this documentation)
2. Using our API clients available in a variety of languages ([Python](https://github.com/Cybrid-app/cybrid-api-bank-python), [Ruby](https://github.com/Cybrid-app/cybrid-api-bank-ruby) or [Typescript](https://github.com/Cybrid-app/cybrid-api-bank-typescript))

Our complete set of APIs allows you to manage resources across three distinct areas: your `Organization`, your `Banks` and your `Identities`. For most of your testing and interaction you'll be using the `Bank` API, which is where the majority of APIs reside.

*The complete set of APIs can be found on the following pages:*

| API                                                              | Description                                                 |
|------------------------------------------------------------------|-------------------------------------------------------------|
| [Organization API](https://docs.cybrid.xyz/reference)   | APIs to manage organizations                                |
| [Bank API](https://docs.cybrid.xyz/reference)                   | APIs to manage banks (and all downstream customer activity) |
| [Identities API](https://docs.cybrid.xyz/reference)                       | APIs to manage organization and bank identities             |

For questions please contact [Support](mailto:support@cybrid.xyz) at any time for assistance, or contact the [Product Team](mailto:product@cybrid.xyz) for product suggestions.

## Authenticating with the API

The Cybrid Platform uses OAuth 2.0 Bearer Tokens to authenticate requests to the platform. Credentials to create `Organization` and `Bank` tokens can be generated via the [Cybrid Sandbox](https://id.production.cybrid.app). Access tokens can be generated for a `Customer` as well via the [Cybrid IdP](https://id.production.cybrid.app) as well.

An `Organization` access token applies broadly to the whole Organization and all of its `Banks`, whereas, a `Bank` access token is specific to an individual Bank. `Customer` tokens, similarly, are scoped to a specific customer in a bank.

Both `Organization` and `Bank` tokens can be created using the OAuth Client Credential Grant flow. Each Organization and Bank has its own unique `Client ID` and `Secret` that allows for machine-to-machine authentication.

A `Bank` can then generate `Customer` access tokens via API using our [Identities API](https://docs.cybrid.xyz/reference).

<font color=\"orange\">**⚠️ Never share your Client ID or Secret publicly or in your source code repository.**</font>

Your `Client ID` and `Secret` can be exchanged for a time-limited `Bearer Token` by interacting with the Cybrid Identity Provider or through interacting with the **Authorize** button in this document.

The following curl command can be used to quickly generate a `Bearer Token` for use in testing the API or demo applications.

```
# Example request when using Bank credentials
curl -X POST https://id.production.cybrid.app/oauth/token -d '{
    \"grant_type\": \"client_credentials\",
    \"client_id\": \"<Your Client ID>\",
    \"client_secret\": \"<Your Secret>\",
    \"scope\": \"banks:read banks:write bank_applications:read accounts:read accounts:write accounts:execute counterparties:read counterparties:pii:read counterparties:write counterparties:execute customers:read customers:pii:read customers:write customers:execute prices:read quotes:execute quotes:read trades:execute trades:read transactions:read transfers:execute transfers:read transfers:write external_bank_accounts:read external_bank_accounts:pii:read transfers:pii:read external_bank_accounts:write external_bank_accounts:execute external_wallets:read external_wallets:write external_wallets:execute workflows:read workflows:execute deposit_addresses:read deposit_addresses:write deposit_addresses:execute deposit_bank_accounts:read deposit_bank_accounts:write deposit_bank_accounts:execute invoices:read invoices:write invoices:execute identity_verifications:read identity_verifications:pii:read identity_verifications:write identity_verifications:execute persona_sessions:execute sardine_sessions:execute invitations:read invitations:execute authorizations:read authorizations:execute external_wallet_groups:read external_wallet_groups:execute external_wallet_members:read external_wallet_members:execute external_wallet_authorizations:read external_wallet_authenticators:read external_wallet_authenticators:execute plans:execute plans:read executions:execute executions:read files:read files:pii:read files:execute\"
  }' -H \"Content-Type: application/json\"

# When using Organization credentials set `scope` to 'organizations:read organizations:write organization_applications:read banks:read banks:write banks:execute bank_applications:read users:read counterparties:read counterparties:pii:read customers:read customers:pii:read accounts:read accounts:write prices:read quotes:execute quotes:read trades:execute trades:read transactions:read transfers:read transfers:write transfers:execute external_bank_accounts:read external_bank_accounts:pii:read transfers:pii:read external_bank_accounts:write external_wallets:read external_wallets:write workflows:read deposit_addresses:read deposit_addresses:write deposit_bank_accounts:read deposit_bank_accounts:write deposit_bank_accounts:execute invoices:read subscription_events:read subscription_events:execute identity_verifications:read identity_verifications:pii:read identity_verifications:execute persona_sessions:execute sardine_sessions:execute plans:execute plans:read executions:execute executions:read files:read files:pii:read files:execute'
```
<font color=\"orange\">**⚠️ Note: The above curl will create a bearer token with full scope access. Delete scopes if you'd like to restrict access.**</font>

## Authentication Scopes

The Cybrid platform supports the use of scopes to control the level of access a token is limited to. Scopes do not grant access to resources; instead, they provide limits, in support of the least privilege principal.

The following scopes are available on the platform and can be requested when generating either an Organization, Bank or Customer token. Generally speaking, the _Read_ scope is required to read and list resources, the _Write_ scope is required to update a resource and the _Execute_ scope is required to create a resource.

An API key created with a subset of scopes can only be used to request tokens for scopes it holds. Requesting a scope the key does not hold returns `invalid_scope`, and a customer token request for a scope the bank API key does not hold is rejected as an invalid parameter.

| Resource              | Read scope (Token Type)                                    | Write scope (Token Type)                      | Execute scope (Token Type)                       |
|-----------------------|------------------------------------------------------------|-----------------------------------------------|--------------------------------------------------|
| Account               | accounts:read (Organization, Bank, Customer)               |                                               | accounts:execute (Bank, Customer)                |
| Bank                  | banks:read (Organization, Bank)                            | banks:write (Organization, Bank)              | banks:execute (Organization)                     |
| Bank Application      | bank_applications:read (Organization, Bank)                |                                               |                                                  |
| Customer              | customers:read (Organization, Bank, Customer)              | customers:write (Bank, Customer)              | customers:execute (Bank)                         |
| Counterparty          | counterparties:read (Organization, Bank, Customer)         | counterparties:write (Bank, Customer)         | counterparties:execute (Bank)                    |
| Deposit Address       | deposit_addresses:read (Organization, Bank, Customer)      | deposit_addresses:write (Bank, Customer)      | deposit_addresses:execute (Bank, Customer)       |
| External Bank Account | external_bank_accounts:read (Organization, Bank, Customer) | external_bank_accounts:write (Bank, Customer) | external_bank_accounts:execute (Bank, Customer)  |
| External Wallet       | external_wallet:read (Organization, Bank, Customer)        |                                               | external_wallet:execute (Bank, Customer)         |
| Organization Application | organization_applications:read (Organization)              |                                               |                                                  |
| Organization          | organizations:read (Organization)                          | organizations:write (Organization)            |                                                  |
| User                  | users:read (Organization)                                  |                                               |                                                  |
| Price                 | prices:read (Bank, Customer)                               |                                               |                                                  |
| Quote                 | quotes:read (Organization, Bank, Customer)                 |                                               | quotes:execute (Organization, Bank, Customer)    |
| Trade                 | trades:read (Organization, Bank, Customer)                 |                                               | trades:execute (Organization, Bank, Customer)    |
| Transfer              | transfers:read (Organization, Bank, Customer)              |                                               | transfers:execute (Organization, Bank, Customer) |
| Workflow              | workflows:read (Organization, Bank, Customer)              |                                               | workflows:execute (Bank, Customer)               |
| Invoice               | invoices:read (Organization, Bank, Customer)               | invoices:write (Bank, Customer)               | invoices:execute (Bank, Customer)                |

API keys and organization users are created, updated and deleted only in the Partner Portal, and subscriptions are managed there exclusively. Tokens issued for an organization API key can list and get organization applications, bank applications and users, and tokens issued for a bank API key can list and get bank applications; neither can create, update or delete them, and neither can reach subscriptions at all. Requesting the `organization_applications:write`, `organization_applications:execute`, `bank_applications:write`, `bank_applications:execute`, `users:write`, `users:execute`, `subscriptions:read`, `subscriptions:write` or `subscriptions:execute` scopes alongside other scopes is tolerated: they are dropped and the token is issued with the rest.

## Available Endpoints

The available APIs for the [Identity](https://docs.cybrid.xyz/reference), [Organization](https://docs.cybrid.xyz/reference) and [Bank](https://docs.cybrid.xyz/reference) API services are listed below:

| API Service  | Model                | API Endpoint Path              | Description                                                                                       |
|--------------|----------------------|--------------------------------|---------------------------------------------------------------------------------------------------|
| Identity     | Bank                 | /api/bank_applications         | Get and list bank API keys                                                                        |
| Identity     | CustomerToken        | /api/customer_tokens           | Create customer JWT access tokens                                                                 |
| Identity     | Organization         | /api/organization_applications | Get and list organization API keys                                                                |
| Identity     | Organization         | /api/users                     | Get and list organization users                                                                   |
| Organization | Organization         | /api/organizations             | APIs to retrieve and update organization name                                                     |
| Bank         | Account              | /api/accounts                  | Create and list accounts, which hold a specific asset for a customers                             |
| Bank         | Asset                | /api/assets                    | Get a list of assets supported by the platform (ex: BTC, ETH)                                     |
| Bank         | Bank                 | /api/banks                     | Create, update and list banks, the parent to customers, accounts, etc                             |
| Bank         | Customer             | /api/customers                 | Create and list customers                                                                         |
| Bank         | Counterparty         | /api/counterparties            | Create and list counterparties                                                                    |
| Bank         | DepositAddress       | /api/deposit_addresses         | Create, get and list deposit addresses                                                            |
| Bank         | ExternalBankAccount  | /api/external_bank_accounts    | Create, get and list external bank accounts, which connect customer bank accounts to the platform |
| Bank         | ExternalWallet       | /api/external_wallets          | Create, get, list and delete external wallets, which connect customer wallets to the platform     |
| Bank         | IdentityVerification | /api/identity_verifications    | Create and list identity verifications, which are performed on customers for KYC                  |
| Bank         | Invoice              | /api/invoices                  | Get and list invoices                                                                             |
| Bank         | PaymentInstruction   | /api/payment_instructions      | Get and list payment instructions for invoices                                                    |
| Bank         | Price                | /api/prices                    | Get the current prices for assets on the platform                                                 |
| Bank         | Quote                | /api/quotes                    | Create and list quotes, which are required to execute trades                                      |
| Bank         | Symbol               | /api/symbols                   | Get a list of symbols supported for trade (ex: BTC-USD)                                           |
| Bank         | Trade                | /api/trades                    | Create and list trades, which buy or sell cryptocurrency                                          |
| Bank         | Transfer             | /api/transfers                 | Create, get and list transfers (e.g., funding, book)                                              |
| Bank         | Workflow             | /api/workflows                 | Create, get and list workflows                                                                    |

## Understanding Object Models & Endpoints

**Organizations**

An `Organization` is meant to represent the organization partnering with Cybrid to use our platform.

An `Organization` typically does not directly interact with `customers`. Instead, an Organization has one or more `banks`, which encompass the financial service offerings of the platform.

**Banks**

A `Bank` is owned by an `Organization` and can be thought of as an environment or container for `customers` and product offerings. Banks are created in either `Sandbox` or `Production` mode, where `Sandbox` is the environment that you would test, prototype and build in prior to moving to `Production`.

An `Organization` can have multiple `banks`, in either `Sandbox` or `Production` environments. A `Sandbox Bank` will be backed by stubbed data and process flows. For instance, funding source transfer processes as well as trades will be simulated rather than performed, however asset prices are representative of real-world values. You have an unlimited amount of simulated fiat currency for testing purposes.

**Customers**

`Customers` represent your banking users on the platform. At present, we offer support for `Individuals` as Customers.

`Customers` must be verified (i.e., KYC'd) in our system before they can play any part on the platform, which means they must have an associated and a passing `Identity Verification`. See the Identity Verifications section for more details on how a customer can be verified.

`Customers` must also have an `Account` to be able to transact, in the desired asset class. See the Accounts APIs for more details on setting up accounts for the customer.


This Python package is automatically generated by the [OpenAPI Generator](https://openapi-generator.tech) project:

- API version: v0.129.1930
- Package version: 1.0.0
- Build package: org.openapitools.codegen.languages.PythonClientCodegen

## Requirements.

Python >=3.6

## Installation & Usage
### pip install

If the python package is hosted on a repository, you can install directly using:

```sh
pip install git+https://github.com/GIT_USER_ID/GIT_REPO_ID.git
```
(you may need to run `pip` with root permission: `sudo pip install git+https://github.com/GIT_USER_ID/GIT_REPO_ID.git`)

Then import the package:
```python
import cybrid_api_bank
```

### Setuptools

Install via [Setuptools](http://pypi.python.org/pypi/setuptools).

```sh
python setup.py install --user
```
(or `sudo python setup.py install` to install the package for all users)

Then import the package:
```python
import cybrid_api_bank
```

## Getting Started

Please follow the [installation procedure](#installation--usage) and then run the following:

```python

import time
import cybrid_api_bank
from pprint import pprint
from cybrid_api_bank.api import accounts_bank_api
from cybrid_api_bank.model.account import Account
from cybrid_api_bank.model.account_list import AccountList
from cybrid_api_bank.model.error_response import ErrorResponse
from cybrid_api_bank.model.patch_account import PatchAccount
from cybrid_api_bank.model.post_account import PostAccount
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
    api_instance = accounts_bank_api.AccountsBankApi(api_client)
    post_account = PostAccount(
        type="trading",
        customer_guid="customer_guid_example",
        asset="asset_example",
        name="name_example",
        labels=[
            "labels_example",
        ],
        external_id="external_id_example",
    ) # PostAccount | 
    idempotency_key = IdempotencyKey("0") # str | A unique key, such as a UUID, that identifies this request and any retries of it. (optional)

    try:
        # Create Account
        api_response = api_instance.create_account(post_account, idempotency_key=idempotency_key)
        pprint(api_response)
    except cybrid_api_bank.ApiException as e:
        print("Exception when calling AccountsBankApi->create_account: %s\n" % e)
```

## Documentation for API Endpoints

All URIs are relative to *https://bank.sandbox.cybrid.app*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*AccountsBankApi* | [**create_account**](docs/AccountsBankApi.md#create_account) | **POST** /api/accounts | Create Account
*AccountsBankApi* | [**get_account**](docs/AccountsBankApi.md#get_account) | **GET** /api/accounts/{account_guid} | Get Account
*AccountsBankApi* | [**list_accounts**](docs/AccountsBankApi.md#list_accounts) | **GET** /api/accounts | List Accounts
*AccountsBankApi* | [**update_account**](docs/AccountsBankApi.md#update_account) | **PATCH** /api/accounts/{account_guid} | Patch Account
*AssetsBankApi* | [**list_assets**](docs/AssetsBankApi.md#list_assets) | **GET** /api/assets | Get assets list
*BanksBankApi* | [**create_bank**](docs/BanksBankApi.md#create_bank) | **POST** /api/banks | Create Bank
*BanksBankApi* | [**get_bank**](docs/BanksBankApi.md#get_bank) | **GET** /api/banks/{bank_guid} | Get Bank
*BanksBankApi* | [**list_banks**](docs/BanksBankApi.md#list_banks) | **GET** /api/banks | Get banks list
*BanksBankApi* | [**update_bank**](docs/BanksBankApi.md#update_bank) | **PATCH** /api/banks/{bank_guid} | Patch Bank
*CounterpartiesBankApi* | [**create_counterparty**](docs/CounterpartiesBankApi.md#create_counterparty) | **POST** /api/counterparties | Create Counterparty
*CounterpartiesBankApi* | [**get_counterparty**](docs/CounterpartiesBankApi.md#get_counterparty) | **GET** /api/counterparties/{counterparty_guid} | Get Counterparty
*CounterpartiesBankApi* | [**list_counterparties**](docs/CounterpartiesBankApi.md#list_counterparties) | **GET** /api/counterparties | Get counterparties list
*CustomersBankApi* | [**create_customer**](docs/CustomersBankApi.md#create_customer) | **POST** /api/customers | Create Customer
*CustomersBankApi* | [**get_customer**](docs/CustomersBankApi.md#get_customer) | **GET** /api/customers/{customer_guid} | Get Customer
*CustomersBankApi* | [**list_customers**](docs/CustomersBankApi.md#list_customers) | **GET** /api/customers | Get customers list
*CustomersBankApi* | [**update_customer**](docs/CustomersBankApi.md#update_customer) | **PATCH** /api/customers/{customer_guid} | Patch Customer
*DepositAddressesBankApi* | [**create_deposit_address**](docs/DepositAddressesBankApi.md#create_deposit_address) | **POST** /api/deposit_addresses | Create Deposit Address
*DepositAddressesBankApi* | [**get_deposit_address**](docs/DepositAddressesBankApi.md#get_deposit_address) | **GET** /api/deposit_addresses/{deposit_address_guid} | Get Deposit Address
*DepositAddressesBankApi* | [**list_deposit_addresses**](docs/DepositAddressesBankApi.md#list_deposit_addresses) | **GET** /api/deposit_addresses | List Deposit Addresses
*DepositAddressesBankApi* | [**update_deposit_address**](docs/DepositAddressesBankApi.md#update_deposit_address) | **PATCH** /api/deposit_addresses/{deposit_address_guid} | Patch Deposit Address
*DepositBankAccountsBankApi* | [**create_deposit_bank_account**](docs/DepositBankAccountsBankApi.md#create_deposit_bank_account) | **POST** /api/deposit_bank_accounts | Create Deposit Bank Account
*DepositBankAccountsBankApi* | [**delete_deposit_bank_account**](docs/DepositBankAccountsBankApi.md#delete_deposit_bank_account) | **DELETE** /api/deposit_bank_accounts/{deposit_bank_account_guid} | Delete Deposit Bank Account
*DepositBankAccountsBankApi* | [**get_deposit_bank_account**](docs/DepositBankAccountsBankApi.md#get_deposit_bank_account) | **GET** /api/deposit_bank_accounts/{deposit_bank_account_guid} | Get Deposit Bank Account
*DepositBankAccountsBankApi* | [**list_deposit_bank_accounts**](docs/DepositBankAccountsBankApi.md#list_deposit_bank_accounts) | **GET** /api/deposit_bank_accounts | List Deposit Bank Accounts
*DepositBankAccountsBankApi* | [**update_deposit_bank_account**](docs/DepositBankAccountsBankApi.md#update_deposit_bank_account) | **PATCH** /api/deposit_bank_accounts/{deposit_bank_account_guid} | Patch Deposit Bank Account
*ExecutionsBankApi* | [**create_execution**](docs/ExecutionsBankApi.md#create_execution) | **POST** /api/executions | Create Execution
*ExecutionsBankApi* | [**get_execution**](docs/ExecutionsBankApi.md#get_execution) | **GET** /api/executions/{execution_guid} | Get Execution
*ExecutionsBankApi* | [**list_executions**](docs/ExecutionsBankApi.md#list_executions) | **GET** /api/executions | Get executions list
*ExternalBankAccountsBankApi* | [**create_external_bank_account**](docs/ExternalBankAccountsBankApi.md#create_external_bank_account) | **POST** /api/external_bank_accounts | Create ExternalBankAccount
*ExternalBankAccountsBankApi* | [**delete_external_bank_account**](docs/ExternalBankAccountsBankApi.md#delete_external_bank_account) | **DELETE** /api/external_bank_accounts/{external_bank_account_guid} | Delete External Bank Account
*ExternalBankAccountsBankApi* | [**get_external_bank_account**](docs/ExternalBankAccountsBankApi.md#get_external_bank_account) | **GET** /api/external_bank_accounts/{external_bank_account_guid} | Get External Bank Account
*ExternalBankAccountsBankApi* | [**list_external_bank_accounts**](docs/ExternalBankAccountsBankApi.md#list_external_bank_accounts) | **GET** /api/external_bank_accounts | Get external bank accounts list
*ExternalBankAccountsBankApi* | [**patch_external_bank_account**](docs/ExternalBankAccountsBankApi.md#patch_external_bank_account) | **PATCH** /api/external_bank_accounts/{external_bank_account_guid} | Patch ExternalBankAccount
*ExternalWalletGroupsBankApi* | [**create_external_wallet_group**](docs/ExternalWalletGroupsBankApi.md#create_external_wallet_group) | **POST** /api/external_wallet_groups | Create ExternalWalletGroup
*ExternalWalletGroupsBankApi* | [**get_external_wallet_group**](docs/ExternalWalletGroupsBankApi.md#get_external_wallet_group) | **GET** /api/external_wallet_groups/{external_wallet_group_guid} | Get External Wallet Group
*ExternalWalletGroupsBankApi* | [**list_external_wallet_groups**](docs/ExternalWalletGroupsBankApi.md#list_external_wallet_groups) | **GET** /api/external_wallet_groups | Get external wallet groups list
*ExternalWalletsBankApi* | [**create_external_wallet**](docs/ExternalWalletsBankApi.md#create_external_wallet) | **POST** /api/external_wallets | Create ExternalWallet
*ExternalWalletsBankApi* | [**delete_external_wallet**](docs/ExternalWalletsBankApi.md#delete_external_wallet) | **DELETE** /api/external_wallets/{external_wallet_guid} | Delete External Wallet
*ExternalWalletsBankApi* | [**get_external_wallet**](docs/ExternalWalletsBankApi.md#get_external_wallet) | **GET** /api/external_wallets/{external_wallet_guid} | Get External Wallet
*ExternalWalletsBankApi* | [**list_external_wallets**](docs/ExternalWalletsBankApi.md#list_external_wallets) | **GET** /api/external_wallets | Get external wallets list
*ExternalWalletsBankApi* | [**update_external_wallet**](docs/ExternalWalletsBankApi.md#update_external_wallet) | **PATCH** /api/external_wallets/{external_wallet_guid} | Patch External Wallet
*FilesBankApi* | [**create_file**](docs/FilesBankApi.md#create_file) | **POST** /api/files | Create File
*FilesBankApi* | [**get_file**](docs/FilesBankApi.md#get_file) | **GET** /api/files/{file_guid} | Get File
*FilesBankApi* | [**list_files**](docs/FilesBankApi.md#list_files) | **GET** /api/files | List Files
*IdentityVerificationsBankApi* | [**create_identity_verification**](docs/IdentityVerificationsBankApi.md#create_identity_verification) | **POST** /api/identity_verifications | Create Identity Verification
*IdentityVerificationsBankApi* | [**get_identity_verification**](docs/IdentityVerificationsBankApi.md#get_identity_verification) | **GET** /api/identity_verifications/{identity_verification_guid} | Get Identity Verification
*IdentityVerificationsBankApi* | [**list_identity_verifications**](docs/IdentityVerificationsBankApi.md#list_identity_verifications) | **GET** /api/identity_verifications | List Identity Verifications
*InvoicesBankApi* | [**get_invoice**](docs/InvoicesBankApi.md#get_invoice) | **GET** /api/invoices/{invoice_guid} | Get Invoice
*InvoicesBankApi* | [**list_invoices**](docs/InvoicesBankApi.md#list_invoices) | **GET** /api/invoices | List Invoices
*PaymentInstructionsBankApi* | [**get_payment_instruction**](docs/PaymentInstructionsBankApi.md#get_payment_instruction) | **GET** /api/payment_instructions/{payment_instruction_guid} | Get Payment Instruction
*PaymentInstructionsBankApi* | [**list_payment_instructions**](docs/PaymentInstructionsBankApi.md#list_payment_instructions) | **GET** /api/payment_instructions | List Payment Instructions
*PersonaSessionsBankApi* | [**create_persona_session**](docs/PersonaSessionsBankApi.md#create_persona_session) | **POST** /api/persona_sessions | Create Persona Session
*PlansBankApi* | [**create_plan**](docs/PlansBankApi.md#create_plan) | **POST** /api/plans | Create Plan
*PlansBankApi* | [**get_plan**](docs/PlansBankApi.md#get_plan) | **GET** /api/plans/{plan_guid} | Get Plan
*PlansBankApi* | [**list_plans**](docs/PlansBankApi.md#list_plans) | **GET** /api/plans | Get plans list
*PricesBankApi* | [**list_prices**](docs/PricesBankApi.md#list_prices) | **GET** /api/prices | Get Price
*QuotesBankApi* | [**create_quote**](docs/QuotesBankApi.md#create_quote) | **POST** /api/quotes | Create Quote
*QuotesBankApi* | [**get_quote**](docs/QuotesBankApi.md#get_quote) | **GET** /api/quotes/{quote_guid} | Get Quote
*QuotesBankApi* | [**list_quotes**](docs/QuotesBankApi.md#list_quotes) | **GET** /api/quotes | Get quotes list
*SardineSessionsBankApi* | [**create_sardine_session**](docs/SardineSessionsBankApi.md#create_sardine_session) | **POST** /api/sardine_sessions | Create Sardine Session
*SymbolsBankApi* | [**list_symbols**](docs/SymbolsBankApi.md#list_symbols) | **GET** /api/symbols | Get Symbols list
*TradesBankApi* | [**create_trade**](docs/TradesBankApi.md#create_trade) | **POST** /api/trades | Create Trade
*TradesBankApi* | [**get_trade**](docs/TradesBankApi.md#get_trade) | **GET** /api/trades/{trade_guid} | Get Trade
*TradesBankApi* | [**list_trades**](docs/TradesBankApi.md#list_trades) | **GET** /api/trades | Get trades list
*TransactionsBankApi* | [**list_transactions**](docs/TransactionsBankApi.md#list_transactions) | **GET** /api/transactions | List Transactions
*TransfersBankApi* | [**cancel_transfer**](docs/TransfersBankApi.md#cancel_transfer) | **DELETE** /api/transfers/{transfer_guid} | Cancel Transfer
*TransfersBankApi* | [**create_transfer**](docs/TransfersBankApi.md#create_transfer) | **POST** /api/transfers | Create Transfer
*TransfersBankApi* | [**get_transfer**](docs/TransfersBankApi.md#get_transfer) | **GET** /api/transfers/{transfer_guid} | Get Transfer
*TransfersBankApi* | [**list_transfers**](docs/TransfersBankApi.md#list_transfers) | **GET** /api/transfers | Get transfers list
*TransfersBankApi* | [**update_transfer**](docs/TransfersBankApi.md#update_transfer) | **PATCH** /api/transfers/{transfer_guid} | Patch Transfer
*WorkflowsBankApi* | [**create_workflow**](docs/WorkflowsBankApi.md#create_workflow) | **POST** /api/workflows | Create Workflow
*WorkflowsBankApi* | [**get_workflow**](docs/WorkflowsBankApi.md#get_workflow) | **GET** /api/workflows/{workflow_guid} | Get Workflow
*WorkflowsBankApi* | [**list_workflows**](docs/WorkflowsBankApi.md#list_workflows) | **GET** /api/workflows | Get workflows list


## Documentation For Models

 - [Account](docs/Account.md)
 - [AccountAssociation](docs/AccountAssociation.md)
 - [AccountList](docs/AccountList.md)
 - [AccountState](docs/AccountState.md)
 - [AccountType](docs/AccountType.md)
 - [ActivityLimit](docs/ActivityLimit.md)
 - [ActivitySide](docs/ActivitySide.md)
 - [ActivityType](docs/ActivityType.md)
 - [Asset](docs/Asset.md)
 - [AssetList](docs/AssetList.md)
 - [AssetTypes](docs/AssetTypes.md)
 - [Balance](docs/Balance.md)
 - [Bank](docs/Bank.md)
 - [BankFeature](docs/BankFeature.md)
 - [BankList](docs/BankList.md)
 - [BankSupportedPayoutSymbolsInner](docs/BankSupportedPayoutSymbolsInner.md)
 - [BankType](docs/BankType.md)
 - [ComplianceCheck](docs/ComplianceCheck.md)
 - [ComplianceCheckOutcome](docs/ComplianceCheckOutcome.md)
 - [ComplianceCheckType](docs/ComplianceCheckType.md)
 - [ComplianceDecision](docs/ComplianceDecision.md)
 - [ComplianceDecisionState](docs/ComplianceDecisionState.md)
 - [ComplianceDecisionType](docs/ComplianceDecisionType.md)
 - [Counterparty](docs/Counterparty.md)
 - [CounterpartyAddress](docs/CounterpartyAddress.md)
 - [CounterpartyAliasesInner](docs/CounterpartyAliasesInner.md)
 - [CounterpartyList](docs/CounterpartyList.md)
 - [CounterpartyName](docs/CounterpartyName.md)
 - [CounterpartyState](docs/CounterpartyState.md)
 - [CounterpartyType](docs/CounterpartyType.md)
 - [Customer](docs/Customer.md)
 - [CustomerAddress](docs/CustomerAddress.md)
 - [CustomerAliasesInner](docs/CustomerAliasesInner.md)
 - [CustomerList](docs/CustomerList.md)
 - [CustomerName](docs/CustomerName.md)
 - [CustomerState](docs/CustomerState.md)
 - [CustomerType](docs/CustomerType.md)
 - [DepositAddress](docs/DepositAddress.md)
 - [DepositAddressFormat](docs/DepositAddressFormat.md)
 - [DepositAddressList](docs/DepositAddressList.md)
 - [DepositAddressState](docs/DepositAddressState.md)
 - [DepositBankAccount](docs/DepositBankAccount.md)
 - [DepositBankAccountAccountDetailsInner](docs/DepositBankAccountAccountDetailsInner.md)
 - [DepositBankAccountCounterpartyAddress](docs/DepositBankAccountCounterpartyAddress.md)
 - [DepositBankAccountList](docs/DepositBankAccountList.md)
 - [DepositBankAccountRoutingDetailsInner](docs/DepositBankAccountRoutingDetailsInner.md)
 - [DepositBankAccountRoutingNumberType](docs/DepositBankAccountRoutingNumberType.md)
 - [DepositBankAccountState](docs/DepositBankAccountState.md)
 - [EffectiveRate](docs/EffectiveRate.md)
 - [ErrorResponse](docs/ErrorResponse.md)
 - [ErrorResponseDetails](docs/ErrorResponseDetails.md)
 - [ErrorResponseDetailsFieldErrorsInner](docs/ErrorResponseDetailsFieldErrorsInner.md)
 - [Execution](docs/Execution.md)
 - [ExecutionList](docs/ExecutionList.md)
 - [ExecutionTravelRuleInfo](docs/ExecutionTravelRuleInfo.md)
 - [ExternalBankAccount](docs/ExternalBankAccount.md)
 - [ExternalBankAccountBalances](docs/ExternalBankAccountBalances.md)
 - [ExternalBankAccountKind](docs/ExternalBankAccountKind.md)
 - [ExternalBankAccountList](docs/ExternalBankAccountList.md)
 - [ExternalBankAccountPiiInner](docs/ExternalBankAccountPiiInner.md)
 - [ExternalBankAccountPiiInnerAddressesInner](docs/ExternalBankAccountPiiInnerAddressesInner.md)
 - [ExternalBankAccountPiiInnerRoutingDetailsInner](docs/ExternalBankAccountPiiInnerRoutingDetailsInner.md)
 - [ExternalBankAccountState](docs/ExternalBankAccountState.md)
 - [ExternalWallet](docs/ExternalWallet.md)
 - [ExternalWalletEnvironment](docs/ExternalWalletEnvironment.md)
 - [ExternalWalletGroup](docs/ExternalWalletGroup.md)
 - [ExternalWalletGroupList](docs/ExternalWalletGroupList.md)
 - [ExternalWalletList](docs/ExternalWalletList.md)
 - [ExternalWalletState](docs/ExternalWalletState.md)
 - [FeeAssociation](docs/FeeAssociation.md)
 - [FeeDetail](docs/FeeDetail.md)
 - [HoldDetail](docs/HoldDetail.md)
 - [IdempotencyKey](docs/IdempotencyKey.md)
 - [IdentificationNumber](docs/IdentificationNumber.md)
 - [IdentityVerification](docs/IdentityVerification.md)
 - [IdentityVerificationBusinessAssociate](docs/IdentityVerificationBusinessAssociate.md)
 - [IdentityVerificationDocument](docs/IdentityVerificationDocument.md)
 - [IdentityVerificationDocumentFile](docs/IdentityVerificationDocumentFile.md)
 - [IdentityVerificationDocumentFileMetadata](docs/IdentityVerificationDocumentFileMetadata.md)
 - [IdentityVerificationList](docs/IdentityVerificationList.md)
 - [IdentityVerificationMethod](docs/IdentityVerificationMethod.md)
 - [IdentityVerificationOptions](docs/IdentityVerificationOptions.md)
 - [IdentityVerificationOutcome](docs/IdentityVerificationOutcome.md)
 - [IdentityVerificationPersonaState](docs/IdentityVerificationPersonaState.md)
 - [IdentityVerificationState](docs/IdentityVerificationState.md)
 - [IdentityVerificationType](docs/IdentityVerificationType.md)
 - [IdentityVerificationWithDetails](docs/IdentityVerificationWithDetails.md)
 - [IdentityVerificationWithDetailsPii](docs/IdentityVerificationWithDetailsPii.md)
 - [IdentityVerificationWithDetailsPiiAddress](docs/IdentityVerificationWithDetailsPiiAddress.md)
 - [IdentityVerificationWithDetailsPiiAliasesInner](docs/IdentityVerificationWithDetailsPiiAliasesInner.md)
 - [IdentityVerificationWithDetailsPiiName](docs/IdentityVerificationWithDetailsPiiName.md)
 - [IdentityVerificationWithDetailsPiiRegisteredAddress](docs/IdentityVerificationWithDetailsPiiRegisteredAddress.md)
 - [IntermediateAccount](docs/IntermediateAccount.md)
 - [Invoice](docs/Invoice.md)
 - [InvoiceList](docs/InvoiceList.md)
 - [LegalEntityName](docs/LegalEntityName.md)
 - [ListRequestPage](docs/ListRequestPage.md)
 - [ListRequestPerPage](docs/ListRequestPerPage.md)
 - [PatchAccount](docs/PatchAccount.md)
 - [PatchBank](docs/PatchBank.md)
 - [PatchCustomer](docs/PatchCustomer.md)
 - [PatchDepositAddress](docs/PatchDepositAddress.md)
 - [PatchDepositBankAccount](docs/PatchDepositBankAccount.md)
 - [PatchExternalBankAccount](docs/PatchExternalBankAccount.md)
 - [PatchExternalWallet](docs/PatchExternalWallet.md)
 - [PatchTransfer](docs/PatchTransfer.md)
 - [PatchTransferParticipant](docs/PatchTransferParticipant.md)
 - [PaymentInstruction](docs/PaymentInstruction.md)
 - [PaymentInstructionList](docs/PaymentInstructionList.md)
 - [PayoutReturnDetails](docs/PayoutReturnDetails.md)
 - [PersonaSession](docs/PersonaSession.md)
 - [PhysicalAddress](docs/PhysicalAddress.md)
 - [Plan](docs/Plan.md)
 - [PlanList](docs/PlanList.md)
 - [PlanReference](docs/PlanReference.md)
 - [PlanTravelRuleInfo](docs/PlanTravelRuleInfo.md)
 - [PlanType](docs/PlanType.md)
 - [PlatformFile](docs/PlatformFile.md)
 - [PlatformFileList](docs/PlatformFileList.md)
 - [PostAccount](docs/PostAccount.md)
 - [PostBank](docs/PostBank.md)
 - [PostBankAccountDetails](docs/PostBankAccountDetails.md)
 - [PostCounterparty](docs/PostCounterparty.md)
 - [PostCounterpartyAddress](docs/PostCounterpartyAddress.md)
 - [PostCounterpartyAliasesInner](docs/PostCounterpartyAliasesInner.md)
 - [PostCounterpartyName](docs/PostCounterpartyName.md)
 - [PostCustomer](docs/PostCustomer.md)
 - [PostCustomerAddress](docs/PostCustomerAddress.md)
 - [PostCustomerAliasesInner](docs/PostCustomerAliasesInner.md)
 - [PostCustomerName](docs/PostCustomerName.md)
 - [PostDepositAddress](docs/PostDepositAddress.md)
 - [PostDepositBankAccount](docs/PostDepositBankAccount.md)
 - [PostExecution](docs/PostExecution.md)
 - [PostExternalBankAccount](docs/PostExternalBankAccount.md)
 - [PostExternalBankAccountCounterpartyAddress](docs/PostExternalBankAccountCounterpartyAddress.md)
 - [PostExternalBankAccountCounterpartyName](docs/PostExternalBankAccountCounterpartyName.md)
 - [PostExternalWallet](docs/PostExternalWallet.md)
 - [PostExternalWalletGroup](docs/PostExternalWalletGroup.md)
 - [PostFee](docs/PostFee.md)
 - [PostFile](docs/PostFile.md)
 - [PostFileMetadata](docs/PostFileMetadata.md)
 - [PostIdentificationNumber](docs/PostIdentificationNumber.md)
 - [PostIdentityVerification](docs/PostIdentityVerification.md)
 - [PostIdentityVerificationAddress](docs/PostIdentityVerificationAddress.md)
 - [PostIdentityVerificationAliasesInner](docs/PostIdentityVerificationAliasesInner.md)
 - [PostIdentityVerificationName](docs/PostIdentityVerificationName.md)
 - [PostIdentityVerificationRegisteredAddress](docs/PostIdentityVerificationRegisteredAddress.md)
 - [PostPersonaSession](docs/PostPersonaSession.md)
 - [PostPlan](docs/PostPlan.md)
 - [PostPlanDestinationAccount](docs/PostPlanDestinationAccount.md)
 - [PostPlanIntermediateAccountsInner](docs/PostPlanIntermediateAccountsInner.md)
 - [PostPlanSourceAccount](docs/PostPlanSourceAccount.md)
 - [PostPlanTravelRuleInfo](docs/PostPlanTravelRuleInfo.md)
 - [PostQuote](docs/PostQuote.md)
 - [PostQuoteEntry](docs/PostQuoteEntry.md)
 - [PostSardineSession](docs/PostSardineSession.md)
 - [PostSupportedPayoutSymbols](docs/PostSupportedPayoutSymbols.md)
 - [PostSupportingDocument](docs/PostSupportingDocument.md)
 - [PostTrade](docs/PostTrade.md)
 - [PostTransfer](docs/PostTransfer.md)
 - [PostTransferParticipant](docs/PostTransferParticipant.md)
 - [PostUltimateBeneficialOwner](docs/PostUltimateBeneficialOwner.md)
 - [PostWorkflow](docs/PostWorkflow.md)
 - [Quote](docs/Quote.md)
 - [QuoteEntry](docs/QuoteEntry.md)
 - [QuoteEntryDestinationAccount](docs/QuoteEntryDestinationAccount.md)
 - [QuoteEntrySourceAccount](docs/QuoteEntrySourceAccount.md)
 - [QuoteList](docs/QuoteList.md)
 - [QuoteSide](docs/QuoteSide.md)
 - [QuoteType](docs/QuoteType.md)
 - [ReturnDetails](docs/ReturnDetails.md)
 - [SardineSession](docs/SardineSession.md)
 - [Stage](docs/Stage.md)
 - [StageIdentifier](docs/StageIdentifier.md)
 - [StageLink](docs/StageLink.md)
 - [SupportingDocument](docs/SupportingDocument.md)
 - [SupportingDocumentFile](docs/SupportingDocumentFile.md)
 - [SymbolPrice](docs/SymbolPrice.md)
 - [SymbolPriceResponse](docs/SymbolPriceResponse.md)
 - [Symbols](docs/Symbols.md)
 - [Trade](docs/Trade.md)
 - [TradeFailureCode](docs/TradeFailureCode.md)
 - [TradeList](docs/TradeList.md)
 - [TradeSide](docs/TradeSide.md)
 - [TradeState](docs/TradeState.md)
 - [TradeType](docs/TradeType.md)
 - [Transaction](docs/Transaction.md)
 - [TransactionList](docs/TransactionList.md)
 - [TransactionListPageInfo](docs/TransactionListPageInfo.md)
 - [TransactionResource](docs/TransactionResource.md)
 - [Transfer](docs/Transfer.md)
 - [TransferAccountType](docs/TransferAccountType.md)
 - [TransferDestinationAccount](docs/TransferDestinationAccount.md)
 - [TransferEntry](docs/TransferEntry.md)
 - [TransferEntryDestinationAccount](docs/TransferEntryDestinationAccount.md)
 - [TransferFailureCode](docs/TransferFailureCode.md)
 - [TransferHoldDetails](docs/TransferHoldDetails.md)
 - [TransferIdentifiersInner](docs/TransferIdentifiersInner.md)
 - [TransferList](docs/TransferList.md)
 - [TransferParticipant](docs/TransferParticipant.md)
 - [TransferSide](docs/TransferSide.md)
 - [TransferSourceAccount](docs/TransferSourceAccount.md)
 - [TransferState](docs/TransferState.md)
 - [TransferType](docs/TransferType.md)
 - [TravelRuleInfoParty](docs/TravelRuleInfoParty.md)
 - [Workflow](docs/Workflow.md)
 - [WorkflowState](docs/WorkflowState.md)
 - [WorkflowType](docs/WorkflowType.md)
 - [WorkflowWithDetails](docs/WorkflowWithDetails.md)
 - [WorkflowsList](docs/WorkflowsList.md)


## Documentation For Authorization


## BearerAuth

- **Type**: Bearer authentication (JWT)


## oauth2

- **Type**: OAuth
- **Flow**: application
- **Authorization URL**: 
- **Scopes**: 
 - **banks:read**: banks read
 - **banks:write**: banks write
 - **bank_applications:read**: bank_applications read
 - **accounts:read**: accounts read
 - **accounts:write**: accounts write
 - **accounts:execute**: accounts execute
 - **counterparties:read**: counterparties read
 - **counterparties:pii:read**: counterparties pii read
 - **counterparties:write**: counterparties write
 - **counterparties:execute**: counterparties execute
 - **customers:read**: customers read
 - **customers:pii:read**: customers pii read
 - **customers:write**: customers write
 - **customers:execute**: customers execute
 - **prices:read**: prices read
 - **quotes:execute**: quotes execute
 - **quotes:read**: quotes read
 - **trades:execute**: trades execute
 - **trades:read**: trades read
 - **transactions:read**: transactions read
 - **transfers:execute**: transfers execute
 - **transfers:read**: transfers read
 - **transfers:write**: transfers write
 - **external_bank_accounts:read**: external_bank_accounts read
 - **external_bank_accounts:pii:read**: external_bank_accounts pii read
 - **transfers:pii:read**: transfers pii read
 - **external_bank_accounts:write**: external_bank_accounts write
 - **external_bank_accounts:execute**: external_bank_accounts execute
 - **external_wallets:read**: external_wallets read
 - **external_wallets:write**: external_wallets write
 - **external_wallets:execute**: external_wallets execute
 - **workflows:read**: workflows read
 - **workflows:execute**: workflows execute
 - **deposit_addresses:read**: deposit_addresses read
 - **deposit_addresses:write**: deposit_addresses write
 - **deposit_addresses:execute**: deposit_addresses execute
 - **deposit_bank_accounts:read**: deposit_bank_accounts read
 - **deposit_bank_accounts:write**: deposit_bank_accounts write
 - **deposit_bank_accounts:execute**: deposit_bank_accounts execute
 - **invoices:read**: invoices read
 - **invoices:write**: invoices write
 - **invoices:execute**: invoices execute
 - **identity_verifications:read**: identity_verifications read
 - **identity_verifications:pii:read**: identity_verifications pii read
 - **identity_verifications:write**: identity_verifications write
 - **identity_verifications:execute**: identity_verifications execute
 - **persona_sessions:execute**: persona_sessions execute
 - **sardine_sessions:execute**: sardine_sessions execute
 - **invitations:read**: invitations read
 - **invitations:execute**: invitations execute
 - **authorizations:read**: authorizations read
 - **authorizations:execute**: authorizations execute
 - **external_wallet_groups:read**: external_wallet_groups read
 - **external_wallet_groups:execute**: external_wallet_groups execute
 - **external_wallet_members:read**: external_wallet_members read
 - **external_wallet_members:execute**: external_wallet_members execute
 - **external_wallet_authorizations:read**: external_wallet_authorizations read
 - **external_wallet_authenticators:read**: external_wallet_authenticators read
 - **external_wallet_authenticators:execute**: external_wallet_authenticators execute
 - **plans:execute**: plans execute
 - **plans:read**: plans read
 - **executions:execute**: executions execute
 - **executions:read**: executions read
 - **files:read**: files read
 - **files:pii:read**: files pii read
 - **files:execute**: files execute
 - **external_wallet_member_sessions:execute**: external_wallet_member_sessions execute
 - **approval_requests:read**: approval_requests read
 - **approval_requests:execute**: approval_requests execute


## Author

support@cybrid.app


## Notes for Large OpenAPI documents
If the OpenAPI document is large, imports in cybrid_api_bank.apis and cybrid_api_bank.models may fail with a
RecursionError indicating the maximum recursion limit has been exceeded. In that case, there are a couple of solutions:

Solution 1:
Use specific imports for apis and models like:
- `from cybrid_api_bank.api.default_api import DefaultApi`
- `from cybrid_api_bank.model.pet import Pet`

Solution 2:
Before importing the package, adjust the maximum recursion limit as shown below:
```
import sys
sys.setrecursionlimit(1500)
import cybrid_api_bank
from cybrid_api_bank.apis import *
from cybrid_api_bank.models import *
```

