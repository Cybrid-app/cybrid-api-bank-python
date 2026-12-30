# PostBank

Request body for bank creation.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the bank. | 
**supported_trading_symbols** | **[str]** | The trading symbols supported by the bank. | 
**supported_fiat_account_assets** | **[str]** | The fiat account assets supported by the bank. | 
**supported_country_codes** | **[str]** | The country codes supported by the bank. | 
**features** | **[str]** | The features supported by the bank. | 
**type** | **str** | The type of bank. | defaults to "sandbox"
**supported_payout_symbols** | [**[PostSupportedPayoutSymbols], none_type**](PostSupportedPayoutSymbols.md) | The payout symbols supported by the bank. This is not yet supported and should be nil or empty. | [optional] 
**cors_allowed_origins** | **[str], none_type** | The list of allowed CORS origin URIs. | [optional] 
**external_id** | **str, none_type** | Your own identifier for the record, set once; must match the regex &#x60;^[A-Za-z0-9_:.-]+$&#x60;. Use a value no one can guess (a random UUID, or a UUIDv5 or HMAC from a secret namespace), never a sequence. Send an &#x60;Idempotency-Key&#x60; with it. After a &#x60;409&#x60;, fetch the record by &#x60;external_id&#x60; and check it matches your request before treating the create as done. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


