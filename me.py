import json
import os
import sys
from catchr import Catchr, ApiException
from catchr_generated import ActionResponse

client = Catchr(os.environ["CATCHR_API_KEY"], os.environ["CATCHR_BASE_URL"])
scenario = json.loads(os.getenv('CATCHR_SCENARIO', '{}'))
try:
    requests = {
        'usage': client.usage,
        'me': client.me,
        'listAccounts': lambda: client.list_accounts(scope="available", platform="facebook-ads"),
        'getAccount': lambda: client.get_account("facebook-ads", "act_111"),
        'createAdsAd': lambda: client.create_ads_ad({'platform': 'facebook-ads', 'source_id': '1', 'account_id': 'act_111', 'parameters': {'name': 'Example campaign', 'campaign': {'name': 'Example campaign'}, 'ad_group': {'name': 'Example campaign'}, 'budget': {'mode': 'amount', 'period': 'daily', 'money': {'amount': '100.00', 'currency': 'USD'}}, 'creative': {'headline': 'Example headline', 'body': 'Example ad copy', 'destination_url': 'https://example.com'}, 'targeting': {'countries': ['US']}}, 'platformOptions': {'special_ad_categories': [], 'budget_level': 'ad_set', 'is_adset_budget_sharing_enabled': False, 'billing_event': 'IMPRESSIONS', 'destination_type': 'WEBSITE', 'publisher_platforms': ['facebook'], 'facebook_positions': ['feed'], 'ad_format': 'SINGLE_IMAGE', 'page_id': '123456789', 'image_hash': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'call_to_action': 'LEARN_MORE'}}, stage=True),
        'updateAdsBudget': lambda: client.update_ads_budget({'platform': 'facebook-ads', 'source_id': '1', 'account_id': 'act_111', 'parameters': {'budget_id': '42', 'money': {'amount': '100.00', 'currency': 'USD'}}, 'platformOptions': {'budget_level': 'campaign'}}, stage=True),
        'createAdsCampaign': lambda: client.create_ads_campaign({'platform': 'facebook-ads', 'source_id': '1', 'account_id': 'act_111', 'parameters': {'name': 'Example campaign', 'budget': {'mode': 'amount', 'period': 'daily', 'money': {'amount': '100.00', 'currency': 'USD'}}}, 'platformOptions': {'special_ad_categories': [], 'budget_level': 'campaign', 'is_adset_budget_sharing_enabled': False}}, stage=True),
        'enableAdsCampaign': lambda: client.enable_ads_campaign({'platform': 'facebook-ads', 'source_id': '1', 'account_id': 'act_111', 'parameters': {'campaign_id': '42'}}, stage=True),
        'getAdsCampaign': lambda: client.get_ads_campaign({'platform': 'facebook-ads', 'source_id': '1', 'account_id': 'act_111', 'parameters': {'campaign_id': '42'}}),
        'listAdsCampaigns': lambda: client.list_ads_campaigns({'platform': 'facebook-ads', 'source_id': '1', 'account_id': 'act_111'}),
        'pauseAdsCampaign': lambda: client.pause_ads_campaign({'platform': 'facebook-ads', 'source_id': '1', 'account_id': 'act_111', 'parameters': {'campaign_id': '42'}}, stage=True),
        'updateAdsCampaign': lambda: client.update_ads_campaign({'platform': 'facebook-ads', 'source_id': '1', 'account_id': 'act_111', 'parameters': {'campaign_id': '42', 'name': 'Example campaign'}}, stage=True),
        'confirmAction': lambda: client.confirm_action({'stage_id': 'stg_0123456789abcdef0123456789abcdef'}),
        'getActionStatus': lambda: client.get_action_status({'stage_id': 'stg_0123456789abcdef0123456789abcdef'}),
        'live_runQuery': lambda: client.analytics.query(scenario["body"]),
        'query_json': lambda: client.analytics.query({'platform': 'facebook-ads', 'accounts': [{'id': 'act_111', 'source_id': '1'}], 'date': 'LAST_7_DAYS', 'fields': ['campaign_name', 'clicks'], 'filters': [{'field': 'clicks', 'type': 'greater_than', 'value': 0}], 'format': 'json'}),
        'query_csv': lambda: client.analytics.query({'platform': 'facebook-ads', 'accounts': [{'id': 'act_111', 'source_id': '1'}], 'date': 'LAST_7_DAYS', 'fields': ['campaign_name', 'clicks'], 'filters': [{'field': 'clicks', 'type': 'greater_than', 'value': 0}], 'format': 'csv'}),
        'unified_fields': lambda: client.unified_fields({'accounts': [{'id': '1234567890', 'source_id': '2'}, {'id': 'act_111', 'source_id': '1'}]}),
        'unified_query_json': lambda: client.unified_query({'accounts': [{'id': '1234567890', 'source_id': '2'}, {'id': 'act_111', 'source_id': '1'}], 'date': 'LAST_7_DAYS', 'fields': ['cost_per_click'], 'format': 'json'}),
        'unified_query_csv': lambda: client.unified_query({'accounts': [{'id': '1234567890', 'source_id': '2'}, {'id': 'act_111', 'source_id': '1'}], 'date': 'LAST_7_DAYS', 'fields': ['cost_per_click'], 'format': 'csv'}),
        'listConnectors': lambda: client.list_connectors(category="ads", capability="source"),
        'getConnector': lambda: client.get_connector("facebook-ads"),
        'listConnectorActions': lambda: client.list_connector_actions("facebook-ads"),
        'getConnectorAction': lambda: client.get_connector_action("facebook-ads", "unknown"),
        'getConnectorDestination': lambda: client.get_connector_destination("big-query"),
        'listConnectorFields': lambda: client.list_connector_fields("amazon-ads", kind="metric", limit=2, options={"report": "SPONSORED_PRODUCTS"}),
        'getConnectorField': lambda: client.get_connector_field("shopify", "customer/city"),
        'live_listCustomFields': lambda: client.analytics.custom_fields.list(scenario["params"]),
        'listCustomFields': lambda: client.analytics.custom_fields.list({'search': 'campagne', 'type': 'dimension', 'archived': 'false', 'limit': 25}),
        'live_createCustomField': lambda: client.analytics.custom_fields.create(scenario["body"], scenario["idempotency_key"]),
        'createCustomField_formula': lambda: client.analytics.custom_fields.create({'name': 'Type de campagne', 'field_id': 'campaign_type', 'type': 'dimension', 'platform': 'google-ads', 'formula': 'CASE WHEN CONTAINS($CampaignName, "BRAND") THEN "Marque" ELSE "Acquisition" END'}, 'campaign-type-demo-01'),
        'createCustomField': lambda: client.analytics.custom_fields.create({'name': 'Type de campagne', 'field_id': 'campaign_type', 'type': 'dimension', 'platform': 'google-ads', 'ast': {'type': 'case', 'when': [{'condition': {'type': 'function_call', 'name': 'CONTAINS', 'arguments': [{'type': 'field_ref', 'field_id': 'CampaignName'}, {'type': 'string_literal', 'value': 'BRAND'}]}, 'result': {'type': 'string_literal', 'value': 'Marque'}}], 'else': {'type': 'string_literal', 'value': 'Acquisition'}}}, 'campaign-type-demo-01'),
        'createCustomField_definition': lambda: client.analytics.custom_fields.create({'definition': {'format_version': 1, 'field_id': 'campaign_type', 'name': 'Type de campagne', 'description': None, 'type': 'dimension', 'computation_phase': 'pre_aggregation', 'is_active': True, 'expressions': [{'scope': {'kind': 'source', 'platform': 'google-ads'}, 'ast': {'type': 'case', 'when': [{'condition': {'type': 'function_call', 'name': 'CONTAINS', 'arguments': [{'type': 'field_ref', 'field_id': 'CampaignName'}, {'type': 'string_literal', 'value': 'BRAND'}]}, 'result': {'type': 'string_literal', 'value': 'Marque'}}], 'else': {'type': 'string_literal', 'value': 'Acquisition'}}}], 'fallback': {'type': 'null_literal'}}}, 'campaign-type-demo-01'),
        'live_formatExpression': lambda: client.analytics.custom_fields.expressions.format(scenario["body"]),
        'formatExpression': lambda: client.analytics.custom_fields.expressions.format({'context': {'platform': 'google-ads'}, 'ast': {'type': 'case', 'when': [{'condition': {'type': 'function_call', 'name': 'CONTAINS', 'arguments': [{'type': 'field_ref', 'field_id': 'CampaignName'}, {'type': 'string_literal', 'value': 'BRAND'}]}, 'result': {'type': 'string_literal', 'value': 'Marque'}}], 'else': {'type': 'string_literal', 'value': 'Acquisition'}}}),
        'live_parseExpression': lambda: client.analytics.custom_fields.expressions.parse(scenario["body"]),
        'parseExpression': lambda: client.analytics.custom_fields.expressions.parse({'context': {'platform': 'google-ads'}, 'formula': 'CASE WHEN CONTAINS($CampaignName, "BRAND") THEN "Marque" ELSE "Acquisition" END'}),
        'live_previewExpression': lambda: client.analytics.custom_fields.expressions.preview(scenario["body"]),
        'previewExpression_formula': lambda: client.analytics.custom_fields.expressions.preview({'platform': 'google-ads', 'source_id': '42', 'account_id': '123', 'start_date': '2026-03-01', 'end_date': '2026-03-02', 'formula': 'CASE WHEN CONTAINS($CampaignName, "BRAND") THEN "Marque" ELSE "Acquisition" END'}),
        'previewExpression': lambda: client.analytics.custom_fields.expressions.preview({'platform': 'google-ads', 'source_id': '42', 'account_id': '123', 'start_date': '2026-03-01', 'end_date': '2026-03-02', 'ast': {'type': 'case', 'when': [{'condition': {'type': 'function_call', 'name': 'CONTAINS', 'arguments': [{'type': 'field_ref', 'field_id': 'CampaignName'}, {'type': 'string_literal', 'value': 'BRAND'}]}, 'result': {'type': 'string_literal', 'value': 'Marque'}}], 'else': {'type': 'string_literal', 'value': 'Acquisition'}}}),
        'previewExpression_definition': lambda: client.analytics.custom_fields.expressions.preview({'context': {'platform': 'google-ads', 'source_id': '42', 'account_id': '123'}, 'definition': {'format_version': 1, 'field_id': 'campaign_type', 'name': 'Type de campagne', 'description': None, 'type': 'dimension', 'computation_phase': 'pre_aggregation', 'is_active': True, 'expressions': [{'scope': {'kind': 'source', 'platform': 'google-ads'}, 'ast': {'type': 'case', 'when': [{'condition': {'type': 'function_call', 'name': 'CONTAINS', 'arguments': [{'type': 'field_ref', 'field_id': 'CampaignName'}, {'type': 'string_literal', 'value': 'BRAND'}]}, 'result': {'type': 'string_literal', 'value': 'Marque'}}], 'else': {'type': 'string_literal', 'value': 'Acquisition'}}}], 'fallback': {'type': 'null_literal'}}, 'sample': {'start_date': '2026-03-01', 'end_date': '2026-03-02', 'limit': 10, 'group_by': [{'type': 'field_ref', 'field_id': 'CampaignName'}]}}),
        'live_validateExpression': lambda: client.analytics.custom_fields.expressions.validate(scenario["body"]),
        'validateExpression_formula': lambda: client.analytics.custom_fields.expressions.validate({'platform': 'google-ads', 'formula': 'CASE WHEN CONTAINS($CampaignName, "BRAND") THEN "Marque" ELSE "Acquisition" END'}),
        'validateExpression': lambda: client.analytics.custom_fields.expressions.validate({'platform': 'google-ads', 'ast': {'type': 'case', 'when': [{'condition': {'type': 'function_call', 'name': 'CONTAINS', 'arguments': [{'type': 'field_ref', 'field_id': 'CampaignName'}, {'type': 'string_literal', 'value': 'BRAND'}]}, 'result': {'type': 'string_literal', 'value': 'Marque'}}], 'else': {'type': 'string_literal', 'value': 'Acquisition'}}}),
        'validateExpression_definition': lambda: client.analytics.custom_fields.expressions.validate({'context': {'platform': 'google-ads'}, 'definition': {'format_version': 1, 'field_id': 'campaign_type', 'name': 'Type de campagne', 'description': None, 'type': 'dimension', 'computation_phase': 'pre_aggregation', 'is_active': True, 'expressions': [{'scope': {'kind': 'source', 'platform': 'google-ads'}, 'ast': {'type': 'case', 'when': [{'condition': {'type': 'function_call', 'name': 'CONTAINS', 'arguments': [{'type': 'field_ref', 'field_id': 'CampaignName'}, {'type': 'string_literal', 'value': 'BRAND'}]}, 'result': {'type': 'string_literal', 'value': 'Marque'}}], 'else': {'type': 'string_literal', 'value': 'Acquisition'}}}], 'fallback': {'type': 'null_literal'}}}),
        'live_listCustomFieldFunctions': lambda: client.analytics.custom_fields.functions.list(),
        'listCustomFieldFunctions': lambda: client.analytics.custom_fields.functions.list(),
        'live_getCustomField': lambda: client.analytics.custom_fields.get(scenario["id"]),
        'getCustomField': lambda: client.analytics.custom_fields.get('cf_123'),
        'live_updateCustomField': lambda: client.analytics.custom_fields.update(scenario["id"], scenario["body"]),
        'updateCustomField_formula': lambda: client.analytics.custom_fields.update('cf_123', {'expected_revision': 1, 'name': 'Catégorie de campagne', 'field_id': 'campaign_type', 'type': 'dimension', 'platform': 'google-ads', 'formula': 'CASE WHEN CONTAINS($CampaignName, "BRAND") THEN "Marque" ELSE "Acquisition" END'}),
        'updateCustomField': lambda: client.analytics.custom_fields.update('cf_123', {'expected_revision': 1, 'name': 'Catégorie de campagne', 'field_id': 'campaign_type', 'type': 'dimension', 'platform': 'google-ads', 'ast': {'type': 'case', 'when': [{'condition': {'type': 'function_call', 'name': 'CONTAINS', 'arguments': [{'type': 'field_ref', 'field_id': 'CampaignName'}, {'type': 'string_literal', 'value': 'BRAND'}]}, 'result': {'type': 'string_literal', 'value': 'Marque'}}], 'else': {'type': 'string_literal', 'value': 'Acquisition'}}}),
        'updateCustomField_definition': lambda: client.analytics.custom_fields.update('cf_123', {'expected_revision': 1, 'definition': {'format_version': 1, 'field_id': 'campaign_type', 'name': 'Catégorie de campagne', 'description': None, 'type': 'dimension', 'computation_phase': 'pre_aggregation', 'is_active': True, 'expressions': [{'scope': {'kind': 'source', 'platform': 'google-ads'}, 'ast': {'type': 'case', 'when': [{'condition': {'type': 'function_call', 'name': 'CONTAINS', 'arguments': [{'type': 'field_ref', 'field_id': 'CampaignName'}, {'type': 'string_literal', 'value': 'BRAND'}]}, 'result': {'type': 'string_literal', 'value': 'Marque'}}], 'else': {'type': 'string_literal', 'value': 'Acquisition'}}}], 'fallback': {'type': 'null_literal'}}}),
        'live_deleteCustomField': lambda: client.analytics.custom_fields.delete(scenario["id"], scenario["if_match"]),
        'deleteCustomField': lambda: client.analytics.custom_fields.delete('cf_123', '"3"'),
        'live_archiveCustomField': lambda: client.analytics.custom_fields.archive(scenario["id"], scenario["body"]),
        'archiveCustomField': lambda: client.analytics.custom_fields.archive('cf_123', {'expected_revision': 2}),
        'live_getCustomFieldDependencies': lambda: client.analytics.custom_fields.dependencies(scenario["id"]),
        'getCustomFieldDependencies': lambda: client.analytics.custom_fields.dependencies('cf_123'),
        'live_unarchiveCustomField': lambda: client.analytics.custom_fields.unarchive(scenario["id"], scenario["body"]),
        'unarchiveCustomField': lambda: client.analytics.custom_fields.unarchive('cf_123', {'expected_revision': 3}),
        'listDestinations': lambda: client.list_destinations(platform="big-query"),
        'getDestination': lambda: client.get_destination("1"),
        'listSources': lambda: client.list_sources(include="accounts"),
        'getSource': lambda: client.get_source("1", include="accounts"),
        'listSourceAccounts': lambda: client.list_source_accounts("1", scope="inactive"),
        'sourceFields': lambda: client.list_connector_fields("shopify", source_id='123', account_id='456'),
        'sourceField': lambda: client.get_connector_field("shopify", "clicks", source_id='123', account_id='456'),
        'fieldOptions': lambda: client.list_connector_fields('facebook-ads', options={'attribution_window': ['1d_click', '1d_view'], 'use_account_attribution_setting': False}),
        'integerOption': lambda: client.list_connector_fields('ahrefs', options={'result_limit': 100}),
    }
    result = requests[sys.argv[1] if sys.argv[1:] else 'me']()
    # Action envelopes omit inapplicable fields. Other resources can have explicit nulls.
    print(json.dumps(result) if not hasattr(result, "model_dump_json") else
          result.model_dump_json(by_alias=True, exclude_none=isinstance(result, ActionResponse)))
except ApiException as error:
    sys.exit(str(error.status))
