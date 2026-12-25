import os
import sys
from catchr import Catchr, ApiException

client = Catchr(os.environ["CATCHR_API_KEY"], os.environ["CATCHR_BASE_URL"])
try:
    requests = {
        'usage': client.usage,
        'me': client.me,
        'listAccounts': lambda: client.list_accounts(scope="available", platform="facebook-ads"),
        'getAccount': lambda: client.get_account("facebook-ads", "act_111"),
        'listConnectors': lambda: client.list_connectors(category="ads", capability="source"),
        'getConnector': lambda: client.get_connector("facebook-ads"),
        'listConnectorActions': lambda: client.list_connector_actions("facebook-ads"),
        'getConnectorAction': lambda: client.get_connector_action("facebook-ads", "unknown"),
        'getConnectorDestination': lambda: client.get_connector_destination("big-query"),
        'listConnectorFields': lambda: client.list_connector_fields("amazon-ads", kind="metric", limit=2, options={"report": "SPONSORED_PRODUCTS"}),
        'getConnectorField': lambda: client.get_connector_field("shopify", "customer/city"),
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
    print(result.model_dump_json(by_alias=True))
except ApiException as error:
    sys.exit(str(error.status))
