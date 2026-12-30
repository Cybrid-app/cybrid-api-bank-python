# PostExecution

Request body for plan creation.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**plan_guid** | **str** | The unique identifier for the plan. | 
**sardine_session_guid** | **str, none_type** | The GUID of a previously created Sardine session. Used to correlate device signals from the Sardine SDK with the execution screening. | [optional] 
**external_id** | **str, none_type** | Your own identifier for the record, set once; must match the regex &#x60;^[A-Za-z0-9_:.-]+$&#x60;. Use a value no one can guess (a random UUID, or a UUIDv5 or HMAC from a secret namespace), never a sequence. Send an &#x60;Idempotency-Key&#x60; with it. After a &#x60;409&#x60;, fetch the record by &#x60;external_id&#x60; and check it matches your request before treating the create as done. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


