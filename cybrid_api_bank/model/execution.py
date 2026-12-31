"""
    Cybrid Bank API

    # Cybrid API documentation  Welcome to Cybrid, an all-in-one crypto platform that enables you to easily **build** and **launch** white-label crypto products or services.  In these documents, you'll find details on how our REST API operates and generally how our platform functions.  If you're looking for our UI SDK Widgets for Web or Mobile (iOS/Android), generated API clients, or demo applications, head over to our [Github repo](https://github.com/Cybrid-app).  💡 We recommend bookmarking the [Cybrid LinkTree](https://linktr.ee/cybridtechnologies) which contains many helpful links to platform resources.  ## Getting Started  This is Cybrid's public interactive API documentation, which allows you to fully test our APIs. If you'd like to use a different tool to exercise our APIs, you can download the [Open API 3.0 yaml](https://docs.cybrid.xyz/reference) for import.  If you're new to our APIs and the Cybrid Platform, follow the below guides to get set up and familiar with the platform:  1. [Introduction](https://docs.cybrid.xyz/docs/introduction) 2. [Platform Overview](https://docs.cybrid.xyz/docs/platform-overview) 3. [Testing with Hosted Web Demo App](https://docs.cybrid.xyz/docs/hosted-demo-app)  In [Getting Started in the Cybrid Sandbox](https://docs.cybrid.xyz/docs/cybrid-sandbox), we walk you through how to use the [Cybrid Sandbox](https://id.sandbox.cybrid.app/) to create a test bank and generate API keys. In [Getting Ready for Trading](https://docs.cybrid.xyz/docs/trade-process), we walk through creating customers, customer identities, accounts, as well as executing quotes and trades.  ## Working with the Cybrid Platform  There are two primary ways you can interact with the Cybrid platform:  1. Directly via our RESTful API (this documentation) 2. Using our API clients available in a variety of languages ([Python](https://github.com/Cybrid-app/cybrid-api-bank-python), [Ruby](https://github.com/Cybrid-app/cybrid-api-bank-ruby) or [Typescript](https://github.com/Cybrid-app/cybrid-api-bank-typescript))  Our complete set of APIs allows you to manage resources across three distinct areas: your `Organization`, your `Banks` and your `Identities`. For most of your testing and interaction you'll be using the `Bank` API, which is where the majority of APIs reside.  *The complete set of APIs can be found on the following pages:*  | API                                                              | Description                                                 | |------------------------------------------------------------------|-------------------------------------------------------------| | [Organization API](https://docs.cybrid.xyz/reference)   | APIs to manage organizations                                | | [Bank API](https://docs.cybrid.xyz/reference)                   | APIs to manage banks (and all downstream customer activity) | | [Identities API](https://docs.cybrid.xyz/reference)                       | APIs to manage organization and bank identities             |  For questions please contact [Support](mailto:support@cybrid.xyz) at any time for assistance, or contact the [Product Team](mailto:product@cybrid.xyz) for product suggestions.  ## Authenticating with the API  The Cybrid Platform uses OAuth 2.0 Bearer Tokens to authenticate requests to the platform. Credentials to create `Organization` and `Bank` tokens can be generated via the [Cybrid Sandbox](https://id.production.cybrid.app). Access tokens can be generated for a `Customer` as well via the [Cybrid IdP](https://id.production.cybrid.app) as well.  An `Organization` access token applies broadly to the whole Organization and all of its `Banks`, whereas, a `Bank` access token is specific to an individual Bank. `Customer` tokens, similarly, are scoped to a specific customer in a bank.  Both `Organization` and `Bank` tokens can be created using the OAuth Client Credential Grant flow. Each Organization and Bank has its own unique `Client ID` and `Secret` that allows for machine-to-machine authentication.  A `Bank` can then generate `Customer` access tokens via API using our [Identities API](https://docs.cybrid.xyz/reference).  <font color=\"orange\">**⚠️ Never share your Client ID or Secret publicly or in your source code repository.**</font>  Your `Client ID` and `Secret` can be exchanged for a time-limited `Bearer Token` by interacting with the Cybrid Identity Provider or through interacting with the **Authorize** button in this document.  The following curl command can be used to quickly generate a `Bearer Token` for use in testing the API or demo applications.  ``` # Example request when using Bank credentials curl -X POST https://id.production.cybrid.app/oauth/token -d '{     \"grant_type\": \"client_credentials\",     \"client_id\": \"<Your Client ID>\",     \"client_secret\": \"<Your Secret>\",     \"scope\": \"banks:read banks:write bank_applications:read accounts:read accounts:write accounts:execute counterparties:read counterparties:pii:read counterparties:write counterparties:execute customers:read customers:pii:read customers:write customers:execute prices:read quotes:execute quotes:read trades:execute trades:read transactions:read transfers:execute transfers:read transfers:write external_bank_accounts:read external_bank_accounts:pii:read transfers:pii:read external_bank_accounts:write external_bank_accounts:execute external_wallets:read external_wallets:write external_wallets:execute workflows:read workflows:execute deposit_addresses:read deposit_addresses:write deposit_addresses:execute deposit_bank_accounts:read deposit_bank_accounts:write deposit_bank_accounts:execute invoices:read invoices:write invoices:execute identity_verifications:read identity_verifications:pii:read identity_verifications:write identity_verifications:execute persona_sessions:execute sardine_sessions:execute invitations:read invitations:execute authorizations:read authorizations:execute external_wallet_groups:read external_wallet_groups:execute external_wallet_members:read external_wallet_members:execute external_wallet_authorizations:read external_wallet_authenticators:read external_wallet_authenticators:execute plans:execute plans:read executions:execute executions:read files:read files:pii:read files:execute\"   }' -H \"Content-Type: application/json\"  # When using Organization credentials set `scope` to 'organizations:read organizations:write organization_applications:read banks:read banks:write banks:execute bank_applications:read users:read counterparties:read counterparties:pii:read customers:read customers:pii:read accounts:read accounts:write prices:read quotes:execute quotes:read trades:execute trades:read transactions:read transfers:read transfers:write transfers:execute external_bank_accounts:read external_bank_accounts:pii:read transfers:pii:read external_bank_accounts:write external_wallets:read external_wallets:write workflows:read deposit_addresses:read deposit_addresses:write deposit_bank_accounts:read deposit_bank_accounts:write deposit_bank_accounts:execute invoices:read subscription_events:read subscription_events:execute identity_verifications:read identity_verifications:pii:read identity_verifications:execute persona_sessions:execute sardine_sessions:execute plans:execute plans:read executions:execute executions:read files:read files:pii:read files:execute' ``` <font color=\"orange\">**⚠️ Note: The above curl will create a bearer token with full scope access. Delete scopes if you'd like to restrict access.**</font>  ## Authentication Scopes  The Cybrid platform supports the use of scopes to control the level of access a token is limited to. Scopes do not grant access to resources; instead, they provide limits, in support of the least privilege principal.  The following scopes are available on the platform and can be requested when generating either an Organization, Bank or Customer token. Generally speaking, the _Read_ scope is required to read and list resources, the _Write_ scope is required to update a resource and the _Execute_ scope is required to create a resource.  An API key created with a subset of scopes can only be used to request tokens for scopes it holds. Requesting a scope the key does not hold returns `invalid_scope`, and a customer token request for a scope the bank API key does not hold is rejected as an invalid parameter.  | Resource              | Read scope (Token Type)                                    | Write scope (Token Type)                      | Execute scope (Token Type)                       | |-----------------------|------------------------------------------------------------|-----------------------------------------------|--------------------------------------------------| | Account               | accounts:read (Organization, Bank, Customer)               |                                               | accounts:execute (Bank, Customer)                | | Bank                  | banks:read (Organization, Bank)                            | banks:write (Organization, Bank)              | banks:execute (Organization)                     | | Bank Application      | bank_applications:read (Organization, Bank)                |                                               |                                                  | | Customer              | customers:read (Organization, Bank, Customer)              | customers:write (Bank, Customer)              | customers:execute (Bank)                         | | Counterparty          | counterparties:read (Organization, Bank, Customer)         | counterparties:write (Bank, Customer)         | counterparties:execute (Bank)                    | | Deposit Address       | deposit_addresses:read (Organization, Bank, Customer)      | deposit_addresses:write (Bank, Customer)      | deposit_addresses:execute (Bank, Customer)       | | External Bank Account | external_bank_accounts:read (Organization, Bank, Customer) | external_bank_accounts:write (Bank, Customer) | external_bank_accounts:execute (Bank, Customer)  | | External Wallet       | external_wallet:read (Organization, Bank, Customer)        |                                               | external_wallet:execute (Bank, Customer)         | | Organization Application | organization_applications:read (Organization)              |                                               |                                                  | | Organization          | organizations:read (Organization)                          | organizations:write (Organization)            |                                                  | | User                  | users:read (Organization)                                  |                                               |                                                  | | Price                 | prices:read (Bank, Customer)                               |                                               |                                                  | | Quote                 | quotes:read (Organization, Bank, Customer)                 |                                               | quotes:execute (Organization, Bank, Customer)    | | Trade                 | trades:read (Organization, Bank, Customer)                 |                                               | trades:execute (Organization, Bank, Customer)    | | Transfer              | transfers:read (Organization, Bank, Customer)              |                                               | transfers:execute (Organization, Bank, Customer) | | Workflow              | workflows:read (Organization, Bank, Customer)              |                                               | workflows:execute (Bank, Customer)               | | Invoice               | invoices:read (Organization, Bank, Customer)               | invoices:write (Bank, Customer)               | invoices:execute (Bank, Customer)                |  API keys and organization users are created, updated and deleted only in the Partner Portal, and subscriptions are managed there exclusively. Tokens issued for an organization API key can list and get organization applications, bank applications and users, and tokens issued for a bank API key can list and get bank applications; neither can create, update or delete them, and neither can reach subscriptions at all. Requesting the `organization_applications:write`, `organization_applications:execute`, `bank_applications:write`, `bank_applications:execute`, `users:write`, `users:execute`, `subscriptions:read`, `subscriptions:write` or `subscriptions:execute` scopes alongside other scopes is tolerated: they are dropped and the token is issued with the rest.  ## Available Endpoints  The available APIs for the [Identity](https://docs.cybrid.xyz/reference), [Organization](https://docs.cybrid.xyz/reference) and [Bank](https://docs.cybrid.xyz/reference) API services are listed below:  | API Service  | Model                | API Endpoint Path              | Description                                                                                       | |--------------|----------------------|--------------------------------|---------------------------------------------------------------------------------------------------| | Identity     | Bank                 | /api/bank_applications         | Get and list bank API keys                                                                        | | Identity     | CustomerToken        | /api/customer_tokens           | Create customer JWT access tokens                                                                 | | Identity     | Organization         | /api/organization_applications | Get and list organization API keys                                                                | | Identity     | Organization         | /api/users                     | Get and list organization users                                                                   | | Organization | Organization         | /api/organizations             | APIs to retrieve and update organization name                                                     | | Bank         | Account              | /api/accounts                  | Create and list accounts, which hold a specific asset for a customers                             | | Bank         | Asset                | /api/assets                    | Get a list of assets supported by the platform (ex: BTC, ETH)                                     | | Bank         | Bank                 | /api/banks                     | Create, update and list banks, the parent to customers, accounts, etc                             | | Bank         | Customer             | /api/customers                 | Create and list customers                                                                         | | Bank         | Counterparty         | /api/counterparties            | Create and list counterparties                                                                    | | Bank         | DepositAddress       | /api/deposit_addresses         | Create, get and list deposit addresses                                                            | | Bank         | ExternalBankAccount  | /api/external_bank_accounts    | Create, get and list external bank accounts, which connect customer bank accounts to the platform | | Bank         | ExternalWallet       | /api/external_wallets          | Create, get, list and delete external wallets, which connect customer wallets to the platform     | | Bank         | IdentityVerification | /api/identity_verifications    | Create and list identity verifications, which are performed on customers for KYC                  | | Bank         | Invoice              | /api/invoices                  | Get and list invoices                                                                             | | Bank         | PaymentInstruction   | /api/payment_instructions      | Get and list payment instructions for invoices                                                    | | Bank         | Price                | /api/prices                    | Get the current prices for assets on the platform                                                 | | Bank         | Quote                | /api/quotes                    | Create and list quotes, which are required to execute trades                                      | | Bank         | Symbol               | /api/symbols                   | Get a list of symbols supported for trade (ex: BTC-USD)                                           | | Bank         | Trade                | /api/trades                    | Create and list trades, which buy or sell cryptocurrency                                          | | Bank         | Transfer             | /api/transfers                 | Create, get and list transfers (e.g., funding, book)                                              | | Bank         | Workflow             | /api/workflows                 | Create, get and list workflows                                                                    |  ## Understanding Object Models & Endpoints  **Organizations**  An `Organization` is meant to represent the organization partnering with Cybrid to use our platform.  An `Organization` typically does not directly interact with `customers`. Instead, an Organization has one or more `banks`, which encompass the financial service offerings of the platform.  **Banks**  A `Bank` is owned by an `Organization` and can be thought of as an environment or container for `customers` and product offerings. Banks are created in either `Sandbox` or `Production` mode, where `Sandbox` is the environment that you would test, prototype and build in prior to moving to `Production`.  An `Organization` can have multiple `banks`, in either `Sandbox` or `Production` environments. A `Sandbox Bank` will be backed by stubbed data and process flows. For instance, funding source transfer processes as well as trades will be simulated rather than performed, however asset prices are representative of real-world values. You have an unlimited amount of simulated fiat currency for testing purposes.  **Customers**  `Customers` represent your banking users on the platform. At present, we offer support for `Individuals` as Customers.  `Customers` must be verified (i.e., KYC'd) in our system before they can play any part on the platform, which means they must have an associated and a passing `Identity Verification`. See the Identity Verifications section for more details on how a customer can be verified.  `Customers` must also have an `Account` to be able to transact, in the desired asset class. See the Accounts APIs for more details on setting up accounts for the customer.   # noqa: E501

    The version of the OpenAPI document: v0.129.1928
    Contact: support@cybrid.app
    Generated by: https://openapi-generator.tech
"""


import re  # noqa: F401
import sys  # noqa: F401

from cybrid_api_bank.model_utils import (  # noqa: F401
    ApiTypeError,
    ModelComposed,
    ModelNormal,
    ModelSimple,
    cached_property,
    change_keys_js_to_python,
    convert_js_args_to_python_args,
    date,
    datetime,
    file_type,
    none_type,
    validate_get_composed_info,
    OpenApiModel
)
from cybrid_api_bank.exceptions import ApiAttributeError


def lazy_import():
    from cybrid_api_bank.model.account_association import AccountAssociation
    from cybrid_api_bank.model.effective_rate import EffectiveRate
    from cybrid_api_bank.model.execution_travel_rule_info import ExecutionTravelRuleInfo
    from cybrid_api_bank.model.fee_association import FeeAssociation
    from cybrid_api_bank.model.hold_detail import HoldDetail
    from cybrid_api_bank.model.intermediate_account import IntermediateAccount
    from cybrid_api_bank.model.plan_reference import PlanReference
    from cybrid_api_bank.model.stage import Stage
    from cybrid_api_bank.model.supporting_document import SupportingDocument
    globals()['AccountAssociation'] = AccountAssociation
    globals()['EffectiveRate'] = EffectiveRate
    globals()['ExecutionTravelRuleInfo'] = ExecutionTravelRuleInfo
    globals()['FeeAssociation'] = FeeAssociation
    globals()['HoldDetail'] = HoldDetail
    globals()['IntermediateAccount'] = IntermediateAccount
    globals()['PlanReference'] = PlanReference
    globals()['Stage'] = Stage
    globals()['SupportingDocument'] = SupportingDocument


class Execution(ModelNormal):
    """NOTE: This class is auto generated by OpenAPI Generator.
    Ref: https://openapi-generator.tech

    Do not edit the class manually.

    Attributes:
      allowed_values (dict): The key is the tuple path to the attribute
          and the for var_name this is (var_name,). The value is a dict
          with a capitalized key describing the allowed value and an allowed
          value. These dicts store the allowed enum values.
      attribute_map (dict): The key is attribute name
          and the value is json key in definition.
      discriminator_value_class_map (dict): A dict to go from the discriminator
          variable value to the discriminator class name.
      validations (dict): The key is the tuple path to the attribute
          and the for var_name this is (var_name,). The value is a dict
          that stores validations for max_length, min_length, max_items,
          min_items, exclusive_maximum, inclusive_maximum, exclusive_minimum,
          inclusive_minimum, and regex.
      additional_properties_type (tuple): A tuple of classes accepted
          as additional properties values.
    """

    allowed_values = {
        ('failure_code',): {
            'None': None,
            'NON_SUFFICIENT_FUNDS': "non_sufficient_funds",
            'REFRESH_REQUIRED': "refresh_required",
            'PARTY_NAME_INVALID': "party_name_invalid",
            'PAYMENT_RAIL_INVALID': "payment_rail_invalid",
            'COMPLIANCE_REJECTION': "compliance_rejection",
            'CANCELLED': "cancelled",
            'REVERSED': "reversed",
            'LIMIT_EXCEEDED': "limit_exceeded",
            'DAILY_LIMIT_EXCEEDED': "daily_limit_exceeded",
            'WEEKLY_LIMIT_EXCEEDED': "weekly_limit_exceeded",
            'MONTHLY_LIMIT_EXCEEDED': "monthly_limit_exceeded",
            'LIFETIME_LIMIT_EXCEEDED': "lifetime_limit_exceeded",
            'NETWORK_FEE_TOO_LOW': "network_fee_too_low",
            'AMOUNT_TOO_LOW': "amount_too_low",
            'INTERNAL_ERROR': "internal_error",
            'INVALID_ADDRESS': "invalid_address",
            'INVALID_DESTINATION': "invalid_destination",
            'CUSTOMER_ACTION_REQUIRED': "customer_action_required",
            'EXTERNAL_VENDOR_ERROR': "external_vendor_error",
            'PAYMENT_REQUEST_EXPIRED': "payment_request_expired",
            'RETURN_RISK_EXCEEDED': "return_risk_exceeded",
            'CUSTOMER_CONTACT_INFO_MISSING': "customer_contact_info_missing",
            'RECIPIENT_CANCELLED': "recipient_cancelled",
            'INVALID_SECURITY_QUESTION': "invalid_security_question",
            'DUPLICATE_TRANSACTION': "duplicate_transaction",
            'UNSUPPORTED': "unsupported",
            'EXPIRED_QUOTE': "expired_quote",
            'MARKET_VOLATILITY': "market_volatility",
            'NOT_FILLED': "not_filled",
            'NO_QUOTE': "no_quote",
            'INVALID_QUOTE_AMOUNT': "invalid_quote_amount",
            'INSUFFICIENT_SOURCE_AMOUNT': "insufficient_source_amount",
            'INSUFFICIENT_DESTINATION_AMOUNT': "insufficient_destination_amount",
        },
        ('purpose_of_transaction',): {
            'None': None,
            'COMPUTER_SERVICES': "computer_services",
            'FAMILY_SUPPORT': "family_support",
            'EDUCATION': "education",
            'GIFT': "gift",
            'CHARITABLE_DONATION': "charitable_donation",
            'MEDICAL_TREATMENT': "medical_treatment",
            'MAINTENANCE_EXPENSES': "maintenance_expenses",
            'TRAVEL': "travel",
            'HOTEL_ACCOMMODATION': "hotel_accommodation",
            'SMALL_VALUE_REMITTANCE': "small_value_remittance",
            'LIBERALIZED_REMITTANCE': "liberalized_remittance",
            'PERSONAL_TRANSFER': "personal_transfer",
            'LOAN_PAYMENT': "loan_payment",
            'TAX_PAYMENT': "tax_payment",
            'CONSTRUCTION_EXPENSES': "construction_expenses",
            'ADVERTISING_EXPENSES': "advertising_expenses",
            'ADVISORY_FEES': "advisory_fees",
            'BUSINESS_INSURANCE': "business_insurance",
            'INSURANCE_CLAIMS': "insurance_claims",
            'DELIVERY_FEES': "delivery_fees",
            'SERVICE_CHARGES': "service_charges",
            'OFFICE_EXPENSES': "office_expenses",
            'PROPERTY_PURCHASE': "property_purchase",
            'PROPERTY_RENTAL': "property_rental",
            'ROYALTY_FEES': "royalty_fees",
            'SHARES_INVESTMENT': "shares_investment",
            'FUND_INVESTMENT': "fund_investment",
            'BILL_PAYMENT': "bill_payment",
            'TRANSPORTATION_FEES': "transportation_fees",
            'SALARY_PAYMENT': "salary_payment",
            'REWARD_PAYMENT': "reward_payment",
            'INFLUENCER_PAYMENT': "influencer_payment",
            'OTHER_FEES': "other_fees",
            'OTHER': "other",
            'EXPORTED_GOODS': "exported_goods",
            'COMMISSION_ON_GOODS': "commission_on_goods",
            'COMMISSION_ON_SERVICES': "commission_on_services",
            'ACCOUNTING_SERVICES': "accounting_services",
            'EXHIBITION_SERVICES': "exhibition_services",
        },
    }

    validations = {
        ('guid',): {
            'max_length': 32,
            'min_length': 32,
        },
        ('plan_guid',): {
            'max_length': 32,
            'min_length': 32,
        },
        ('external_id',): {
            'max_length': 64,
            'min_length': 1,
        },
        ('bank_guid',): {
            'max_length': 32,
            'min_length': 32,
        },
        ('customer_guid',): {
            'max_length': 32,
            'min_length': 32,
        },
    }

    @cached_property
    def additional_properties_type():
        """
        This must be a method because a model may have properties that are
        of type self, this must run after the class is loaded
        """
        lazy_import()
        return (bool, date, datetime, dict, float, int, list, str, none_type,)  # noqa: E501

    _nullable = False

    @cached_property
    def openapi_types():
        """
        This must be a method because a model may have properties that are
        of type self, this must run after the class is loaded

        Returns
            openapi_types (dict): The key is attribute name
                and the value is attribute type.
        """
        lazy_import()
        return {
            'guid': (str,),  # noqa: E501
            'type': (str,),  # noqa: E501
            'plan_guid': (str,),  # noqa: E501
            'created_at': (datetime,),  # noqa: E501
            'updated_at': (datetime,),  # noqa: E501
            'state': (str,),  # noqa: E501
            'source_account': (AccountAssociation,),  # noqa: E501
            'destination_account': (AccountAssociation,),  # noqa: E501
            'stages': ([Stage],),  # noqa: E501
            'fees': ([FeeAssociation],),  # noqa: E501
            'travel_rule_info': (ExecutionTravelRuleInfo,),  # noqa: E501
            'external_id': (str, none_type,),  # noqa: E501
            'bank_guid': (str, none_type,),  # noqa: E501
            'customer_guid': (str, none_type,),  # noqa: E501
            'failure_code': (str, none_type,),  # noqa: E501
            'intermediate_accounts': ([IntermediateAccount], none_type,),  # noqa: E501
            'effective_rate': (EffectiveRate,),  # noqa: E501
            'holds': ([HoldDetail], none_type,),  # noqa: E501
            'purpose_of_transaction': (str, none_type,),  # noqa: E501
            'supporting_documents': ([SupportingDocument], none_type,),  # noqa: E501
            'references': ([PlanReference], none_type,),  # noqa: E501
            'labels': ([str], none_type,),  # noqa: E501
        }

    @cached_property
    def discriminator():
        return None


    attribute_map = {
        'guid': 'guid',  # noqa: E501
        'type': 'type',  # noqa: E501
        'plan_guid': 'plan_guid',  # noqa: E501
        'created_at': 'created_at',  # noqa: E501
        'updated_at': 'updated_at',  # noqa: E501
        'state': 'state',  # noqa: E501
        'source_account': 'source_account',  # noqa: E501
        'destination_account': 'destination_account',  # noqa: E501
        'stages': 'stages',  # noqa: E501
        'fees': 'fees',  # noqa: E501
        'travel_rule_info': 'travel_rule_info',  # noqa: E501
        'external_id': 'external_id',  # noqa: E501
        'bank_guid': 'bank_guid',  # noqa: E501
        'customer_guid': 'customer_guid',  # noqa: E501
        'failure_code': 'failure_code',  # noqa: E501
        'intermediate_accounts': 'intermediate_accounts',  # noqa: E501
        'effective_rate': 'effective_rate',  # noqa: E501
        'holds': 'holds',  # noqa: E501
        'purpose_of_transaction': 'purpose_of_transaction',  # noqa: E501
        'supporting_documents': 'supporting_documents',  # noqa: E501
        'references': 'references',  # noqa: E501
        'labels': 'labels',  # noqa: E501
    }

    read_only_vars = {
    }

    _composed_schemas = {}

    @classmethod
    @convert_js_args_to_python_args
    def _from_openapi_data(cls, guid, type, plan_guid, created_at, updated_at, state, source_account, destination_account, stages, fees, travel_rule_info, *args, **kwargs):  # noqa: E501
        """Execution - a model defined in OpenAPI

        Args:
            guid (str): Auto-generated unique identifier for the quote.
            type (str): The type of product the plan is for; one of remittance, bill_pay, disbursement, invoice_pay, deposit, withdrawal, conversion, rebalance, deposit_return, withdrawal_return, or payout_return.
            plan_guid (str): The unique identifier for the plan.
            created_at (datetime): ISO8601 datetime the record was created at.
            updated_at (datetime): ISO8601 datetime the record was last updated at.
            state (str): The state of the execution; one of storing, executing, completed, failed, or reviewing.
            source_account (AccountAssociation):
            destination_account (AccountAssociation):
            stages ([Stage]): The stages of the execution.
            fees ([FeeAssociation]): The fees associated with the execution.
            travel_rule_info (ExecutionTravelRuleInfo):

        Keyword Args:
            _check_type (bool): if True, values for parameters in openapi_types
                                will be type checked and a TypeError will be
                                raised if the wrong type is input.
                                Defaults to True
            _path_to_item (tuple/list): This is a list of keys or values to
                                drill down to the model in received_data
                                when deserializing a response
            _spec_property_naming (bool): True if the variable names in the input data
                                are serialized names, as specified in the OpenAPI document.
                                False if the variable names in the input data
                                are pythonic names, e.g. snake case (default)
            _configuration (Configuration): the instance to use when
                                deserializing a file_type parameter.
                                If passed, type conversion is attempted
                                If omitted no type conversion is done.
            _visited_composed_classes (tuple): This stores a tuple of
                                classes that we have traveled through so that
                                if we see that class again we will not use its
                                discriminator again.
                                When traveling through a discriminator, the
                                composed schema that is
                                is traveled through is added to this set.
                                For example if Animal has a discriminator
                                petType and we pass in "Dog", and the class Dog
                                allOf includes Animal, we move through Animal
                                once using the discriminator, and pick Dog.
                                Then in Dog, we will make an instance of the
                                Animal class but this time we won't travel
                                through its discriminator because we passed in
                                _visited_composed_classes = (Animal,)
            external_id (str, none_type): Your identifier for the record, set on create; null when none was set.. [optional]  # noqa: E501
            bank_guid (str, none_type): The unique identifier for the bank.. [optional]  # noqa: E501
            customer_guid (str, none_type): The unique identifier for the customer.. [optional]  # noqa: E501
            failure_code (str, none_type): The failure code for failed executions. Failures without a documented code are reported as internal_error.. [optional]  # noqa: E501
            intermediate_accounts ([IntermediateAccount], none_type): Intermediate accounts explicitly requested by the caller that were actually used to disambiguate the plan.. [optional]  # noqa: E501
            effective_rate (EffectiveRate): [optional]  # noqa: E501
            holds ([HoldDetail], none_type): The holds placed on the execution.. [optional]  # noqa: E501
            purpose_of_transaction (str, none_type): The purpose of transaction for the execution.. [optional]  # noqa: E501
            supporting_documents ([SupportingDocument], none_type): Supporting documents attached to the execution's plan. Optional when type is remittance or type is invoice_pay.. [optional]  # noqa: E501
            references ([PlanReference], none_type): Objects this execution references. A return execution references the returned execution and stage; a returned execution references the return execution(s) that returned it.. [optional]  # noqa: E501
            labels ([str], none_type): The labels associated with the execution.. [optional]  # noqa: E501
        """

        _check_type = kwargs.pop('_check_type', True)
        _spec_property_naming = kwargs.pop('_spec_property_naming', True)
        _path_to_item = kwargs.pop('_path_to_item', ())
        _configuration = kwargs.pop('_configuration', None)
        _visited_composed_classes = kwargs.pop('_visited_composed_classes', ())

        self = super(OpenApiModel, cls).__new__(cls)

        if args:
            for arg in args:
                if isinstance(arg, dict):
                    kwargs.update(arg)
                else:
                    raise ApiTypeError(
                        "Invalid positional arguments=%s passed to %s. Remove those invalid positional arguments." % (
                            args,
                            self.__class__.__name__,
                        ),
                        path_to_item=_path_to_item,
                        valid_classes=(self.__class__,),
                    )

        self._data_store = {}
        self._check_type = _check_type
        self._spec_property_naming = _spec_property_naming
        self._path_to_item = _path_to_item
        self._configuration = _configuration
        self._visited_composed_classes = _visited_composed_classes + (self.__class__,)

        self.guid = guid
        self.type = type
        self.plan_guid = plan_guid
        self.created_at = created_at
        self.updated_at = updated_at
        self.state = state
        self.source_account = source_account
        self.destination_account = destination_account
        self.stages = stages
        self.fees = fees
        self.travel_rule_info = travel_rule_info
        for var_name, var_value in kwargs.items():
            if var_name not in self.attribute_map and \
                        self._configuration is not None and \
                        self._configuration.discard_unknown_keys and \
                        self.additional_properties_type is None:
                # discard variable.
                continue
            setattr(self, var_name, var_value)
        return self

    required_properties = set([
        '_data_store',
        '_check_type',
        '_spec_property_naming',
        '_path_to_item',
        '_configuration',
        '_visited_composed_classes',
    ])

    @convert_js_args_to_python_args
    def __init__(self, guid, type, plan_guid, created_at, updated_at, state, source_account, destination_account, stages, fees, travel_rule_info, *args, **kwargs):  # noqa: E501
        """Execution - a model defined in OpenAPI

        Args:
            guid (str): Auto-generated unique identifier for the quote.
            type (str): The type of product the plan is for; one of remittance, bill_pay, disbursement, invoice_pay, deposit, withdrawal, conversion, rebalance, deposit_return, withdrawal_return, or payout_return.
            plan_guid (str): The unique identifier for the plan.
            created_at (datetime): ISO8601 datetime the record was created at.
            updated_at (datetime): ISO8601 datetime the record was last updated at.
            state (str): The state of the execution; one of storing, executing, completed, failed, or reviewing.
            source_account (AccountAssociation):
            destination_account (AccountAssociation):
            stages ([Stage]): The stages of the execution.
            fees ([FeeAssociation]): The fees associated with the execution.
            travel_rule_info (ExecutionTravelRuleInfo):

        Keyword Args:
            _check_type (bool): if True, values for parameters in openapi_types
                                will be type checked and a TypeError will be
                                raised if the wrong type is input.
                                Defaults to True
            _path_to_item (tuple/list): This is a list of keys or values to
                                drill down to the model in received_data
                                when deserializing a response
            _spec_property_naming (bool): True if the variable names in the input data
                                are serialized names, as specified in the OpenAPI document.
                                False if the variable names in the input data
                                are pythonic names, e.g. snake case (default)
            _configuration (Configuration): the instance to use when
                                deserializing a file_type parameter.
                                If passed, type conversion is attempted
                                If omitted no type conversion is done.
            _visited_composed_classes (tuple): This stores a tuple of
                                classes that we have traveled through so that
                                if we see that class again we will not use its
                                discriminator again.
                                When traveling through a discriminator, the
                                composed schema that is
                                is traveled through is added to this set.
                                For example if Animal has a discriminator
                                petType and we pass in "Dog", and the class Dog
                                allOf includes Animal, we move through Animal
                                once using the discriminator, and pick Dog.
                                Then in Dog, we will make an instance of the
                                Animal class but this time we won't travel
                                through its discriminator because we passed in
                                _visited_composed_classes = (Animal,)
            external_id (str, none_type): Your identifier for the record, set on create; null when none was set.. [optional]  # noqa: E501
            bank_guid (str, none_type): The unique identifier for the bank.. [optional]  # noqa: E501
            customer_guid (str, none_type): The unique identifier for the customer.. [optional]  # noqa: E501
            failure_code (str, none_type): The failure code for failed executions. Failures without a documented code are reported as internal_error.. [optional]  # noqa: E501
            intermediate_accounts ([IntermediateAccount], none_type): Intermediate accounts explicitly requested by the caller that were actually used to disambiguate the plan.. [optional]  # noqa: E501
            effective_rate (EffectiveRate): [optional]  # noqa: E501
            holds ([HoldDetail], none_type): The holds placed on the execution.. [optional]  # noqa: E501
            purpose_of_transaction (str, none_type): The purpose of transaction for the execution.. [optional]  # noqa: E501
            supporting_documents ([SupportingDocument], none_type): Supporting documents attached to the execution's plan. Optional when type is remittance or type is invoice_pay.. [optional]  # noqa: E501
            references ([PlanReference], none_type): Objects this execution references. A return execution references the returned execution and stage; a returned execution references the return execution(s) that returned it.. [optional]  # noqa: E501
            labels ([str], none_type): The labels associated with the execution.. [optional]  # noqa: E501
        """

        _check_type = kwargs.pop('_check_type', True)
        _spec_property_naming = kwargs.pop('_spec_property_naming', False)
        _path_to_item = kwargs.pop('_path_to_item', ())
        _configuration = kwargs.pop('_configuration', None)
        _visited_composed_classes = kwargs.pop('_visited_composed_classes', ())

        if args:
            for arg in args:
                if isinstance(arg, dict):
                    kwargs.update(arg)
                else:
                    raise ApiTypeError(
                        "Invalid positional arguments=%s passed to %s. Remove those invalid positional arguments." % (
                            args,
                            self.__class__.__name__,
                        ),
                        path_to_item=_path_to_item,
                        valid_classes=(self.__class__,),
                    )

        self._data_store = {}
        self._check_type = _check_type
        self._spec_property_naming = _spec_property_naming
        self._path_to_item = _path_to_item
        self._configuration = _configuration
        self._visited_composed_classes = _visited_composed_classes + (self.__class__,)

        self.guid = guid
        self.type = type
        self.plan_guid = plan_guid
        self.created_at = created_at
        self.updated_at = updated_at
        self.state = state
        self.source_account = source_account
        self.destination_account = destination_account
        self.stages = stages
        self.fees = fees
        self.travel_rule_info = travel_rule_info
        for var_name, var_value in kwargs.items():
            if var_name not in self.attribute_map and \
                        self._configuration is not None and \
                        self._configuration.discard_unknown_keys and \
                        self.additional_properties_type is None:
                # discard variable.
                continue
            setattr(self, var_name, var_value)
            if var_name in self.read_only_vars:
                raise ApiAttributeError(f"`{var_name}` is a read-only attribute. Use `from_openapi_data` to instantiate "
                                     f"class with read only attributes.")
