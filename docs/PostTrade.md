# PostTrade

Request body for trade creation.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**quote_guid** | **str** | The associated quote&#39;s identifier. | 
**trade_type** | **str, none_type** | The type of trade. | [optional]  if omitted the server will use the default value of "platform"
**fiat_account_guid** | **str, none_type** | The identifier for the fiat account to use for the trade. Required if the customer or bank has multiple fiat accounts. | [optional] 
**expected_error** | **str, none_type** | The optional expected error to simulate trade failure. | [optional] 
**labels** | **[str], none_type** | The labels associated with the trade. | [optional] 
**external_id** | **str, none_type** | Your own identifier for the record, set once; must match the regex &#x60;^[A-Za-z0-9_:.-]+$&#x60;. Use a value no one can guess (a random UUID, or a UUIDv5 or HMAC from a secret namespace), never a sequence. Send an &#x60;Idempotency-Key&#x60; with it. After a &#x60;409&#x60;, fetch the record by &#x60;external_id&#x60; and check it matches your request before treating the create as done. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


