# ExternalBankAccountPiiInnerRoutingDetailsInner


## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**routing_number_type** | **str, none_type** | The type of routing number; one of CPA, ABA, or IFSC. Null for an identifier-only account, such as an Interac e-Transfer email or phone number. | 
**routing_number** | **str, none_type** | The routing number. Null for an identifier-only account, such as an Interac e-Transfer email or phone number. | 
**payment_rail** | **str, none_type** | The payment rail this routing entry is configured for; one of EFT, ACH, RTP, FEDNOW, WIRE, SPEI, PIX, TED, COELSA, PSE, ETRANSFER, IFSC, UPI, SBP, BEFTN, NGBANK, LBTR, SEPA, EASY_PAISA, FINJA, JAZZ_CASH, NAYA_PAY, SADA_PAY, KEBANK, HKBANK, MPESA, CNBANK, FPS, ALIPAY, BKASH, NAGAD, UNSPECIFIED, or BOOK. Null for accounts that did not specify a rail. | [optional] 
**account_designation** | **str, none_type** | Account designation for India IFSC and UPI accounts; one of NRE, NRO, RESIDENT_INDIVIDUAL, RESIDENT_CORPORATE, or CORPORATE_NRO. Null for non-India accounts. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


