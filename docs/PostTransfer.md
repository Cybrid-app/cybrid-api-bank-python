# PostTransfer

Request body for transfer creation.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**quote_guid** | **str** | The associated quote&#39;s identifier. | 
**transfer_type** | **str** | The type of transfer. | 
**external_bank_account_guid** | **str, none_type** | The customer&#39;s &#39;plaid&#39;, &#39;plaid_processor_token&#39;, or &#39;raw_routing_details&#39; external bank account&#39;s identifier. Required for ACH, EFT, WIRE, and RTP payment rails. For the e-transfer rail, this is the &#39;raw_routing_details&#39; external bank account to request the funds from on a deposit, or to send them to on a withdrawal; omit it for a gateway-only transfer. Required when transfer_type is instant_funding. Optional when transfer_type is funding. | [optional] 
**fiat_account_guid** | **str, none_type** | The identifier for the fiat account to use for the transfer. Required if the customer or bank has multiple fiat accounts. Optional when transfer_type is funding. | [optional] 
**send_as_deposit_bank_account_guid** | **str, none_type** | The deposit bank account&#39;s identifier. Only valid for withdrawals. The deposit bank account must be owned by the customer or bank initiating the transfer. When deposit bank account enforcement is on for the bank, a withdrawal resolves it automatically to the main deposit bank account and, if supplied, it must match. When omitted, a withdrawal resolves it to the fiat account&#39;s main deposit bank account where one is available on the payout&#39;s provider. Optional when transfer_type is funding. | [optional] 
**payment_rail** | **str, none_type** | The desired payment rail to initiate the transfer for. If omitted, the quote&#39;s payment_rail is used, else the default for the bank&#39;s country. Must match the quote&#39;s payment_rail when both are given. Optional when transfer_type is funding. | [optional] 
**beneficiary_memo** | **str, none_type** | The memo to send to the counterparty. Optional when transfer_type is funding. | [optional] 
**security_question** | **str, none_type** | The security question to send with an Interac E-Transfer withdrawal. Only accepted for e-transfer rail withdrawals; must be paired with security_answer. Optional when transfer_type is funding. | [optional] 
**security_answer** | **str, none_type** | The security answer the recipient must provide to claim an Interac E-Transfer. Only accepted for e-transfer rail withdrawals; must be paired with security_question. Optional when transfer_type is funding. | [optional] 
**source_participants** | [**[PostTransferParticipant], none_type**](PostTransferParticipant.md) | The source participants for the transfer. Required when transfer_type is funding, transfer_type is instant_funding, transfer_type is book, or transfer_type is crypto. | [optional] 
**destination_participants** | [**[PostTransferParticipant], none_type**](PostTransferParticipant.md) | The destination participants for the transfer. Required when transfer_type is funding, transfer_type is instant_funding, transfer_type is book, or transfer_type is crypto. | [optional] 
**sardine_session_guid** | **str, none_type** | The GUID of a previously created Sardine session. Used to correlate device signals from the Sardine SDK with the transfer screening. Optional when transfer_type is funding, transfer_type is instant_funding, or transfer_type is crypto. | [optional] 
**bank_fiat_account_guid** | **str, none_type** | The identifier for the fiat account to use for the transfer. Required if the bank has multiple fiat accounts. Optional when transfer_type is instant_funding. | [optional] 
**customer_fiat_account_guid** | **str, none_type** | The identifier for the fiat account to use for the transfer. Required if the customer has multiple fiat accounts. Optional when transfer_type is instant_funding. | [optional] 
**source_account_guid** | **str, none_type** | The source account&#39;s identifier. Required when transfer_type is book or transfer_type is inter_account. | [optional] 
**destination_account_guid** | **str, none_type** | The destination account&#39;s identifier. Required when transfer_type is book or transfer_type is inter_account. | [optional] 
**external_wallet_guid** | **str, none_type** | The customer&#39;s external wallet&#39;s identifier. Optional when transfer_type is crypto. | [optional] 
**expected_behaviours** | **[str], none_type** | The optional expected behaviour to simulate. Only applicable for transfers under sandbox banks. The force_review behaviour will force the transfer to be reviewed for funding, instant_funding and crypto transfers. | [optional] 
**labels** | **[str], none_type** | The labels associated with the transfer. | [optional] 
**external_id** | **str, none_type** | Your own identifier for the record, set once; must match the regex &#x60;^[A-Za-z0-9_:.-]+$&#x60;. Use a value no one can guess (a random UUID, or a UUIDv5 or HMAC from a secret namespace), never a sequence. Send an &#x60;Idempotency-Key&#x60; with it. After a &#x60;409&#x60;, fetch the record by &#x60;external_id&#x60; and check it matches your request before treating the create as done. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


