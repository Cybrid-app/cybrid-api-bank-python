# PostExternalWallet

Request body for external wallet creation.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name of the external wallet. | 
**asset** | **str** | The asset code. | 
**address** | **str** | The blockchain wallet address for the wallet. | 
**customer_guid** | **str, none_type** | The customer identifier. | [optional] 
**counterparty_guid** | **str, none_type** | The counterparty identifier. | [optional] 
**external_wallet_group_guid** | **str, none_type** | The external wallet group identifier. Links the wallet to a completed group of the same customer. Not allowed with a tag or counterparty. A create that names a group returns 501 while external wallet groups are not enabled for the bank. | [optional] 
**tag** | **str, none_type** | The blockchain tag to use when transferring crypto to the wallet. | [optional] 
**expected_behaviours** | **[str], none_type** | The optional expected behaviour to simulate. Only applicable wallets under sandbox banks. | [optional] 
**external_id** | **str, none_type** | Your own identifier for the record, set once; must match the regex &#x60;^[A-Za-z0-9_:.-]+$&#x60;. Use a value no one can guess (a random UUID, or a UUIDv5 or HMAC from a secret namespace), never a sequence. Send an &#x60;Idempotency-Key&#x60; with it. After a &#x60;409&#x60;, fetch the record by &#x60;external_id&#x60; and check it matches your request before treating the create as done. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


