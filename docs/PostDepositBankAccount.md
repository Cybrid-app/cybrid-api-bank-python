# PostDepositBankAccount

Request body for deposit bank account creation.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The account type. To generate deposit bank accounts with their own unique account number set this to \&quot;main\&quot;. To generate deposit bank accounts with the same account number as the parent deposit bank account set this to \&quot;sub_account\&quot;. This setting will only generate a unique identifier for the deposit bank and will not result in a unique account number being generated. \&quot;sub_account\&quot; is only  available for customer-level deposit bank accounts. | 
**account_guid** | **str** | The fiat or reserve account guid. | 
**name** | **str, none_type** | The name of the deposit bank account. | [optional] 
**customer_guid** | **str, none_type** | The unique identifier for the customer. | [optional] 
**parent_deposit_bank_account_guid** | **str, none_type** | The unique identifier for the bank-level deposit bank account. This is only required for sub-accounts. Required when type is sub_account. | [optional] 
**labels** | **[str], none_type** | The labels associated with the bank account. | [optional] 
**external_id** | **str, none_type** | Your own identifier for the record, set once; must match the regex &#x60;^[A-Za-z0-9_:.-]+$&#x60;. Use a value no one can guess (a random UUID, or a UUIDv5 or HMAC from a secret namespace), never a sequence. Send an &#x60;Idempotency-Key&#x60; with it. After a &#x60;409&#x60;, fetch the record by &#x60;external_id&#x60; and check it matches your request before treating the create as done. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


