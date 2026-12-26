# Catchr Python SDK

Private preview of the Catchr public API. Build from this checkout with `python -m pip install .`.

## Discover connectors, inspect inventory and check organization usage

Supply `CATCHR_API_KEY` through your environment or secret manager. Keep the key
out of source control and browser code. Use a server with Catchr public API v1
enabled. Run each example separately. The lookup for an unknown action
demonstrates HTTP 404.

### GET /v1/accounts – List accounts across sources grouped by platform and account ID

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.list_accounts(scope="available", platform="facebook-ads").model_dump_json(by_alias=True))
~~~

### GET /v1/accounts/{platform}/{id} – Get one account and its source activations

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.get_account("facebook-ads", "act_111").model_dump_json(by_alias=True))
~~~

### GET /v1/connectors – List available connectors

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.list_connectors(category="ads", capability="source").model_dump_json(by_alias=True))
~~~

### GET /v1/connectors/{platform} – Describe the capabilities and options of a connector

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.get_connector("facebook-ads").model_dump_json(by_alias=True))
~~~

### GET /v1/connectors/{platform}/actions – List supported actions

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.list_connector_actions("facebook-ads").model_dump_json(by_alias=True))
~~~

### GET /v1/connectors/{platform}/actions/{id} – Describe an available action

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.get_connector_action("facebook-ads", "unknown").model_dump_json(by_alias=True))
~~~

### GET /v1/connectors/{platform}/destination – Describe destination job options

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.get_connector_destination("big-query").model_dump_json(by_alias=True))
~~~

### GET /v1/connectors/{platform}/source/fields – Search fields for a connector, report or connected account

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.list_connector_fields("amazon-ads", kind="metric", limit=2, options={"report": "SPONSORED_PRODUCTS"}).model_dump_json(by_alias=True))
~~~

### GET /v1/connectors/{platform}/source/fields/{id} – Describe one field for the selected context

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.get_connector_field("shopify", "customer/city").model_dump_json(by_alias=True))
~~~

### GET /v1/destinations – List configured export destinations

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.list_destinations(platform="big-query").model_dump_json(by_alias=True))
~~~

### GET /v1/destinations/{id} – Inspect a destination and its public settings

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.get_destination("1").model_dump_json(by_alias=True))
~~~

### GET /v1/me – Identify the organization associated with the API key

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.me().model_dump_json(by_alias=True))
~~~

### GET /v1/usage – Get organization usage and limits for the last 30 days

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.usage().model_dump_json(by_alias=True))
~~~

### POST /v1/query – Query one or more accounts as JSON or CSV

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.query({'platform': 'facebook-ads', 'accounts': [{'id': 'act_111', 'source_id': '1'}], 'date': 'LAST_7_DAYS', 'fields': ['campaign_name', 'clicks'], 'filters': [{'field': 'clicks', 'type': 'greater_than', 'value': 0}], 'format': 'json'}))
~~~

### GET /v1/sources – List configured sources and account counts

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.list_sources(include="accounts").model_dump_json(by_alias=True))
~~~

### GET /v1/sources/{id} – Inspect a configured source

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.get_source("1", include="accounts").model_dump_json(by_alias=True))
~~~

### GET /v1/sources/{id}/accounts – List accounts with activation relative to one source

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.list_source_accounts("1", scope="inactive").model_dump_json(by_alias=True))
~~~

The identity response contains an organization with a string ID and a name.

~~~json
{"organization":{"id":"12345","name":"Acme Agency"}}
~~~

The usage response covers the rolling last 30 days. Each summary contains `used`
and `limit` for platforms and accounts. A null limit means unlimited capacity.
Identify an account by its platform and ID. See `usage.json` for a complete example.

If you receive HTTP 401, check that the key is current. Replace it if someone
regenerated the company key. If the organization is unexpected, check which
company supplied your key before making further requests.

## Verify the checkout

Run `python3 verify.py` to build and exercise the client against a local test server.
No real credentials are required.

Generated from Catchr public OpenAPI 1.0.0 by Atome.
Submit changes to the generation templates there. The bundled contract SHA-256 is
`0a8e0bb0e5edfaacc60b8b041e420fdc4ed4e544794ce0d5e5e7e0a3640b959d`.
