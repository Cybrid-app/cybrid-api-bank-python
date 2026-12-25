# IdentityVerificationWithDetailsPii

The personally identifiable information associated with the identity verification. Not returned (null) for account ownership verifications of accounts linked through Plaid (account_kind `plaid` or `plaid_processor_token`).

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | [**IdentityVerificationWithDetailsPiiName**](IdentityVerificationWithDetailsPiiName.md) |  | [optional] 
**aliases** | [**[IdentityVerificationWithDetailsPiiAliasesInner], none_type**](IdentityVerificationWithDetailsPiiAliasesInner.md) | The business attested aliases. | [optional] 
**address** | [**IdentityVerificationWithDetailsPiiAddress**](IdentityVerificationWithDetailsPiiAddress.md) |  | [optional] 
**date_of_birth** | **date, none_type** | The attested date of birth. | [optional] 
**phone_number** | **str, none_type** | The attested phone number. | [optional] 
**email_address** | **str, none_type** | The attested email address. | [optional] 
**occupation** | **str, none_type** | The attested occupation. | [optional] 
**citizenship** | **str, none_type** | The ISO 3166 country 2-Alpha country code of the customer&#39;s citizenship. | [optional] 
**source_of_funds** | **str, none_type** | The customer&#39;s source of funds. | [optional] 
**website** | **str, none_type** | The attested website. | [optional] 
**nature_of_business** | **str, none_type** | The attested nature of business. | [optional] 
**registered_address** | [**IdentityVerificationWithDetailsPiiRegisteredAddress**](IdentityVerificationWithDetailsPiiRegisteredAddress.md) |  | [optional] 
**business_industry** | **str, none_type** | The attested business industry. | [optional] 
**business_funds_source** | **str, none_type** | The attested business funds source. | [optional] 
**business_funds_destination** | **str, none_type** | The attested business funds destination. | [optional] 
**business_type** | **str, none_type** | The attested business type. | [optional] 
**business_incorporation_date** | **date, none_type** | The attested business incorporation date. | [optional] 
**identification_numbers** | [**[IdentificationNumber], none_type**](IdentificationNumber.md) | The attested identification numbers. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


