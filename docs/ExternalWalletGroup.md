# ExternalWalletGroup

Response body for external wallet groups.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**guid** | **str** | Auto-generated unique identifier for the external wallet group. | 
**bank_guid** | **str** | The unique identifier for the bank. | 
**customer_guid** | **str** | The unique identifier for the customer. | 
**state** | **str** | The state of the external wallet group; one of storing, pending, completed, failed, deleting, and deleted. | 
**created_at** | **datetime** | ISO8601 datetime the record was created at. | 
**updated_at** | **datetime** | ISO8601 datetime the record was last updated at. | 
**account_type** | **str** | The purpose of the external wallet group; one of non_custodial_external_wallets. | defaults to "non_custodial_external_wallets"
**account_kind** | **str** | The provider flavour of the group; one of coinbase_smart_account. | defaults to "coinbase_smart_account"
**failure_code** | **str, none_type** | The failure code for failed external wallet groups. | [optional]  if omitted the server will use the default value of "enrolment_expired"
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


