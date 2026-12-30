# Workflow


## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**guid** | **str** | Auto-generated unique identifier for the workflow. | [optional] 
**external_id** | **str, none_type** | Your identifier for the record, set on create; null when none was set. | [optional] 
**bank_guid** | **str, none_type** | The associated banks&#39;s identifier. | [optional] 
**customer_guid** | **str, none_type** | The associated customer&#39;s identifier. | [optional] 
**type** | **str** | The type of workflow; one of plaid. | [optional] 
**state** | **str** | The state of the workflow; one of storing, completed, or failed. | [optional] 
**failure_code** | **str, none_type** | The failure code for failed workflows. | [optional] 
**created_at** | **datetime** | ISO8601 datetime the record was created at. | [optional] 
**updated_at** | **datetime** | ISO8601 datetime the record was last updated at. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


