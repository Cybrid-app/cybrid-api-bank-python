# Execution


## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**guid** | **str** | Auto-generated unique identifier for the quote. | 
**type** | **str** | The type of product the plan is for; one of remittance, bill_pay, disbursement, invoice_pay, deposit, withdrawal, conversion, rebalance, deposit_return, withdrawal_return, or payout_return. | 
**plan_guid** | **str** | The unique identifier for the plan. | 
**created_at** | **datetime** | ISO8601 datetime the record was created at. | 
**updated_at** | **datetime** | ISO8601 datetime the record was last updated at. | 
**state** | **str** | The state of the execution; one of storing, executing, completed, failed, or reviewing. | 
**source_account** | [**AccountAssociation**](AccountAssociation.md) |  | 
**destination_account** | [**AccountAssociation**](AccountAssociation.md) |  | 
**stages** | [**[Stage]**](Stage.md) | The stages of the execution. | 
**fees** | [**[FeeAssociation]**](FeeAssociation.md) | The fees associated with the execution. | 
**travel_rule_info** | [**ExecutionTravelRuleInfo**](ExecutionTravelRuleInfo.md) |  | 
**external_id** | **str, none_type** | Your identifier for the record, set on create; null when none was set. | [optional] 
**bank_guid** | **str, none_type** | The unique identifier for the bank. | [optional] 
**customer_guid** | **str, none_type** | The unique identifier for the customer. | [optional] 
**failure_code** | **str, none_type** | The failure code for failed executions. Failures without a documented code are reported as internal_error. | [optional] 
**intermediate_accounts** | [**[IntermediateAccount], none_type**](IntermediateAccount.md) | Intermediate accounts explicitly requested by the caller that were actually used to disambiguate the plan. | [optional] 
**effective_rate** | [**EffectiveRate**](EffectiveRate.md) |  | [optional] 
**holds** | [**[HoldDetail], none_type**](HoldDetail.md) | The holds placed on the execution. | [optional] 
**purpose_of_transaction** | **str, none_type** | The purpose of transaction for the execution. | [optional] 
**supporting_documents** | [**[SupportingDocument], none_type**](SupportingDocument.md) | Supporting documents attached to the execution&#39;s plan. Optional when type is remittance or type is invoice_pay. | [optional] 
**references** | [**[PlanReference], none_type**](PlanReference.md) | Objects this execution references. A return execution references the returned execution and stage; a returned execution references the return execution(s) that returned it. | [optional] 
**labels** | **[str], none_type** | The labels associated with the execution. | [optional] 
**any string name** | **bool, date, datetime, dict, float, int, list, str, none_type** | any string name can be used but the value must be the correct type | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


