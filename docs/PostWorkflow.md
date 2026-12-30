# PostWorkflow

Request body for workflow creation.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The workflow type. | defaults to "plaid"
**external_id** | **str, none_type** | Your own identifier for the record, set once; must match the regex &#x60;^[A-Za-z0-9_:.-]+$&#x60;. Use a value no one can guess (a random UUID, or a UUIDv5 or HMAC from a secret namespace), never a sequence. Send an &#x60;Idempotency-Key&#x60; with it. After a &#x60;409&#x60;, fetch the record by &#x60;external_id&#x60; and check it matches your request before treating the create as done. | [optional] 
**kind** | **str, none_type** | The Plaid workflow kind. Required when type is plaid. | [optional] 
**customer_guid** | **str, none_type** | The customer identifier associated with the workflow. Optional when type is plaid and kind is link_token_create. | [optional] 
**external_bank_account_guid** | **str, none_type** | The external bank account identifier associated with the workflow. Required when type is plaid and kind is link_token_update. | [optional] 
**language** | **str, none_type** | The language to initialize Plaid link. Required when type is plaid. | [optional] 
**link_customization_name** | **str, none_type** | The customization name for Plaid link. For English, use \&quot;default\&quot;. For Spanish, use \&quot;spanish_customization\&quot;. Required when type is plaid. | [optional] 
**redirect_uri** | **str** | The redirect URI for Plaid link. Optional when type is plaid. | [optional] 
**android_package_name** | **str** | The Android package name for Plaid link. Optional when type is plaid. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


