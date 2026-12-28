"""Run from the checkout root after installing the SDK."""
import json
import os
from pathlib import Path

from catchr import Catchr

client = Catchr(os.environ["CATCHR_API_KEY"], os.getenv("CATCHR_BASE_URL", "https://api.catchr.io/v1"))
print(json.dumps(client.analytics.query(json.loads(Path("query.json").read_text()))))
