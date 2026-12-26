# Catchr Python SDK

[![Client checks](https://github.com/catchr/catchr-python/actions/workflows/client.yml/badge.svg?branch=main)](https://github.com/catchr/catchr-python/actions/workflows/client.yml)
[![License MIT](https://img.shields.io/badge/license-MIT-7d41f5)](LICENSE)
[![API v1](https://img.shields.io/badge/Catchr_API-v1-1c1642)](https://docs.catchr.io/api/)

Query marketing data from [Catchr](https://www.catchr.io). Discover available
fields, find active accounts and export a campaign report as JSON or CSV.

[API reference](https://docs.catchr.io/api/) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

## Install from source

This is a private preview. From the repository root, use Python 3.10+ in an activated virtual environment.

~~~sh
python -m pip install .
~~~

The package and its import name are both `catchr`.

## Verify your workspace

Store the key from **Settings → API** in the `CATCHR_API_KEY` environment
variable on your server. Keep it out of source control and browser code.
Leave `CATCHR_BASE_URL` unset for Catchr. Only override it for a trusted
test server with a separate test key.

~~~python
import os
from catchr import Catchr

client = Catchr(api_key=os.environ["CATCHR_API_KEY"])
print(client.me().model_dump_json(by_alias=True))
~~~

Check the organization name and string ID before requesting any data.

## Get campaign clicks for the last seven days

[Find your active Facebook Ads account and source](https://docs.catchr.io/api/query/).
Replace `act_111` and `1` in [query.json](query.json) with those IDs.
Run the [campaign example](examples/campaigns.py) from the repository root.

~~~sh
python examples/campaigns.py
~~~

Example output

~~~json
[{"campaign_name":"Paris, France","clicks":12}]
~~~

An empty array means no rows matched. Check the date range and filters.
For HTTP 401, verify the workspace and replace stale keys. For HTTP 404,
check the requested identifier and whether the connector supports the action.

## Operation reference

Run examples separately with your own IDs. The unknown action example
demonstrates HTTP 404. Usage covers the rolling last 30 days. A null
limit means unlimited capacity. See [usage.json](usage.json).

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

## Verify the checkout

Before customizing the sample, run `python3 verify.py` with the prerequisites
above and Python 3.10+ with venv. Rust builds also need rustfmt and clippy.
The local test server uses synthetic credentials and checks the campaign output.

Generated from [Catchr OpenAPI 1.0.0](openapi.json).
Contract SHA-256 `70666aa7499c4f8496fd678da5dc11853b44102decf1cc765fd8abcd124e4efe`.
