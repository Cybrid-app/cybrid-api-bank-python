# PostCounterparty

Request body for counterparty creation.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The counterparty&#39;s type. | 
**address** | [**PostCounterpartyAddress**](PostCounterpartyAddress.md) |  | 
**customer_guid** | **str, none_type** | The owning customer&#39;s identifier. | [optional] 
**customer_relationship** | **str, none_type** | The counterparty&#39;s relationship to the owning customer. | [optional] 
**name** | [**PostCounterpartyName**](PostCounterpartyName.md) |  | [optional] 
**aliases** | [**[PostCounterpartyAliasesInner], none_type**](PostCounterpartyAliasesInner.md) | The aliases of the counterparty. Optional when type is business. | [optional] 
**date_of_birth** | **date, none_type** | The counterparty&#39;s date of birth. Optional when type is individual. | [optional] 
**email_address** | **str, none_type** | The counterparty&#39;s email address. | [optional] 
**phone_number** | **str, none_type** | The counterparty&#39;s phone number. | [optional] 
**identification_numbers** | [**[PostIdentificationNumber], none_type**](PostIdentificationNumber.md) | The counterparty&#39;s identification numbers. | [optional] 
**labels** | **[str], none_type** | The labels associated with the counterparty. | [optional] 
**external_id** | **str, none_type** | Your own identifier for the record, set once; must match the regex &#x60;^[A-Za-z0-9_:.-]+$&#x60;. Use a value no one can guess (a random UUID, or a UUIDv5 or HMAC from a secret namespace), never a sequence. Send an &#x60;Idempotency-Key&#x60; with it. After a &#x60;409&#x60;, fetch the record by &#x60;external_id&#x60; and check it matches your request before treating the create as done. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


