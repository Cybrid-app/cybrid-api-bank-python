# PostExternalWalletGroup

Request body for external wallet group creation.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**customer_guid** | **str** | The customer identifier. | 
**account_type** | **str** | The purpose of the external wallet group. | defaults to "non_custodial_external_wallets"
**account_kind** | **str** | The provider flavour of the external wallet group. | defaults to "coinbase_smart_account"
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


