# PostIdentityVerificationRegisteredAddress

The customer's registered address. Required for attested business registration V3. Optional when type is kyc and method is attested_business_registration.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**street** | **str** | The first line of the address. | 
**city** | **str** | The city of the address. | 
**country_code** | **str** | The ISO 3166 country 2-Alpha country code of the address. | 
**street2** | **str, none_type** | The optional second line of the address. | [optional] 
**subdivision** | **str, none_type** | The ISO 3166-2 subdivision code of the address. Applicable only for countries that use subnational states, provinces, lands, oblasts or regions. | [optional] 
**postal_code** | **str, none_type** | The postal, zip or post code of the address. Applicable only for countries that use postal, zip or post codes. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


