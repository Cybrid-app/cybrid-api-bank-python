# DepositBankAccount


## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**guid** | **str** | Auto-generated unique identifier for the identity verification. | [optional] 
**external_id** | **str, none_type** | Your identifier for the record, set on create; null when none was set. | [optional] 
**name** | **str, none_type** | The name of the deposit bank account. | [optional] 
**type** | **str** | The account type; one of main or sub_account. | [optional] 
**bank_guid** | **str** | The address&#39; bank identifier. | [optional] 
**customer_guid** | **str, none_type** | The address&#39; customer identifier. | [optional] 
**account_guid** | **str** | The address&#39; account identifier. | [optional] 
**created_at** | **datetime** | ISO8601 datetime the record was created at. | [optional] 
**updated_at** | **datetime** | ISO8601 datetime the record was last updated at. | [optional] 
**deleted_at** | **datetime, none_type** | ISO8601 datetime the record was last deleted at. | [optional] 
**asset** | **str** | The asset the transfer is related to, e.g., USD. | [optional] 
**state** | **str** | The state of the deposit bank account; one of storing, created, deleting, deleted, reviewing, failed, or expired. | [optional] 
**failure_code** | **str, none_type** | The failure code for the failed deposit bank account; one of compliance_rejection. | [optional] 
**unique_memo_id** | **str** | The unique memo identifier for the deposit bank account. This is used to identify the recipient when sending funds to the account. This value MUST be included in all wire transfers to this account. | [optional] 
**counterparty_name** | **str, none_type** | The name of the account holder. | [optional] 
**counterparty_address** | [**DepositBankAccountCounterpartyAddress**](DepositBankAccountCounterpartyAddress.md) |  | [optional] 
**account_details** | [**[DepositBankAccountAccountDetailsInner], none_type**](DepositBankAccountAccountDetailsInner.md) | The account details for the bank account. | [optional] 
**routing_details** | [**[DepositBankAccountRoutingDetailsInner], none_type**](DepositBankAccountRoutingDetailsInner.md) | The account details for the bank account. | [optional] 
**parent_deposit_bank_account_guid** | **str, none_type** | The unique identifier for the bank-level deposit bank account. This is only set for sub-accounts. | [optional] 
**labels** | **[str], none_type** | The labels associated with the address. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


