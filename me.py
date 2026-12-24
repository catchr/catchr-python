import os
import sys
from catchr import Catchr, ApiException

client = Catchr(os.environ["CATCHR_API_KEY"], os.environ["CATCHR_BASE_URL"])
try:
    print(client.me().model_dump_json())
except ApiException as error:
    sys.exit(str(error.status))
