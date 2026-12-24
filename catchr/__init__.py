"""Typed Catchr client."""
import catchr_generated as api
from catchr_generated.exceptions import ApiException

__all__ = ["Catchr", "ApiException"]


class Catchr:
    def __init__(self, api_key: str, base_url: str = "https://api.catchr.io/v1"):
        config = api.Configuration(host=base_url.rstrip("/"), access_token=api_key)
        self._client = api.ApiClient(config)

    def me(self) -> api.Me:
        return api.OrganizationApi(self._client).get_identity(_request_timeout=30)

    def usage(self) -> api.Usage:
        return api.OrganizationApi(self._client).get_usage(_request_timeout=30)
