# PostCustomer

Request body for customer creation.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The type of customer. | 
**bank_guid** | **str, none_type** | The unique identifier for the bank. Required for organization tokens; ignored for bank tokens. | [optional] 
**address** | [**PostCustomerAddress**](PostCustomerAddress.md) |  | [optional] 
**phone_number** | **str, none_type** | The customer&#39;s phone number. | [optional] 
**email_address** | **str, none_type** | The customer&#39;s email address. | [optional] 
**identification_numbers** | [**[PostIdentificationNumber], none_type**](PostIdentificationNumber.md) | The customer&#39;s identification numbers. | [optional] 
**name** | [**PostCustomerName**](PostCustomerName.md) |  | [optional] 
**date_of_birth** | **date, none_type** | The customer&#39;s date of birth. Optional when type is individual. | [optional] 
**aliases** | [**[PostCustomerAliasesInner], none_type**](PostCustomerAliasesInner.md) | The aliases of the customer. Optional when type is business. | [optional] 
**website** | **str, none_type** | The customer&#39;s website. Optional when type is business. | [optional] 
**labels** | **[str], none_type** | The labels associated with the customer. | [optional] 
**external_id** | **str, none_type** | Your own identifier for the record, set once; must match the regex &#x60;^[A-Za-z0-9_:.-]+$&#x60;. Use a value no one can guess (a random UUID, or a UUIDv5 or HMAC from a secret namespace), never a sequence. Send an &#x60;Idempotency-Key&#x60; with it. After a &#x60;409&#x60;, fetch the record by &#x60;external_id&#x60; and check it matches your request before treating the create as done. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


