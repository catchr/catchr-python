"""Typed Catchr client."""
import json
from typing import Any
import catchr_generated as api
from catchr_generated import Query, QueryAccount, QueryFilter, UnifiedField, UnifiedFieldList, UnifiedFields, UnifiedQuery
from catchr_generated.exceptions import ApiException

__all__ = [
    "Catchr", "ApiException", "Query", "QueryAccount", "QueryFilter",
    "UnifiedQuery", "UnifiedFields", "UnifiedFieldList", "UnifiedField",
]


class Catchr:
    def __init__(self, api_key: str, base_url: str = "https://api.catchr.io/v1"):
        config = api.Configuration(host=base_url.rstrip("/"), access_token=api_key)
        # The generator may pick application/problem+json from an error response.
        # Successful requests negotiate JSON. The query body selects CSV explicitly.
        self._client = api.ApiClient(config, header_name="Accept", header_value="application/json")

    def query(self, body: Query | dict[str, Any]) -> list[dict[str, Any]] | str:
        request = body if isinstance(body, Query) else Query.model_validate(body)
        response = api.AnalyticsApi(self._client).run_query_without_preload_content(request, _request_timeout=30)
        content = response.read()
        if response.status != 200:
            raise ApiException(status=response.status, reason=response.reason)
        return content.decode("utf-8") if request.format == "csv" else json.loads(content)

    def unified_query(self, body: UnifiedQuery | dict[str, Any]) -> list[dict[str, Any]] | str:
        request = body if isinstance(body, UnifiedQuery) else UnifiedQuery.model_validate(body)
        response = api.AnalyticsApi(self._client).run_unified_query_without_preload_content(request, _request_timeout=30)
        content = response.read()
        if response.status != 200:
            raise ApiException(status=response.status, reason=response.reason)
        return content.decode("utf-8") if request.format == "csv" else json.loads(content)

    def unified_fields(self, body: UnifiedFields | dict[str, Any]) -> UnifiedFieldList:
        request = body if isinstance(body, UnifiedFields) else UnifiedFields.model_validate(body)
        return api.AnalyticsApi(self._client).list_unified_fields(request, _request_timeout=30)

    def list_accounts(self, platform: str | None = None, scope: str | None = None, search: str | None = None, limit: int | None = None, cursor: str | None = None) -> api.AccountList:
        return api.AccountsApi(self._client).list_accounts(platform, scope, search, limit, cursor, _request_timeout=30)

    def get_account(self, platform: str, id: str) -> api.Account:
        return api.AccountsApi(self._client).get_account(platform, id, _request_timeout=30)

    def list_connectors(self, category: str | None = None, capability: str | None = None) -> api.ConnectorList:
        return api.ConnectorsApi(self._client).list_connectors(category, capability, _request_timeout=30)

    def get_connector(self, platform: str) -> api.Connector:
        return api.ConnectorsApi(self._client).get_connector(platform, _request_timeout=30)

    def list_connector_actions(self, platform: str) -> api.ConnectorActions:
        return api.ConnectorsApi(self._client).list_connector_actions(platform, _request_timeout=30)

    def get_connector_action(self, platform: str, id: str) -> api.ConnectorAction:
        return api.ConnectorsApi(self._client).get_connector_action(platform, id, _request_timeout=30)

    def get_connector_destination(self, platform: str) -> api.ConnectorDestination:
        return api.ConnectorsApi(self._client).get_connector_destination(platform, _request_timeout=30)

    def list_connector_fields(self, platform: str, kind: str | None = None, search: str | None = None, group: str | None = None, origin: str | None = None, limit: int | None = None, cursor: str | None = None, source_id: str | None = None, account_id: str | None = None, options: dict[str, str | bool | int | float | list[str]] | None = None) -> api.ConnectorFields:
        return api.ConnectorsApi(self._client).list_connector_fields(platform, kind, search, group, origin, limit, cursor, source_id, account_id, options, _request_timeout=30)

    def get_connector_field(self, platform: str, id: str, source_id: str | None = None, account_id: str | None = None, options: dict[str, str | bool | int | float | list[str]] | None = None) -> api.ConnectorFieldDetail:
        return api.ConnectorsApi(self._client).get_connector_field(platform, id, source_id, account_id, options, _request_timeout=30)

    def list_destinations(self, platform: str | None = None, limit: int | None = None, cursor: str | None = None) -> api.DestinationList:
        return api.DestinationsApi(self._client).list_destinations(platform, limit, cursor, _request_timeout=30)

    def get_destination(self, id: str) -> api.Destination:
        return api.DestinationsApi(self._client).get_destination(id, _request_timeout=30)

    def me(self) -> api.Me:
        return api.OrganizationApi(self._client).get_identity(_request_timeout=30)

    def usage(self) -> api.Usage:
        return api.OrganizationApi(self._client).get_usage(_request_timeout=30)

    def list_sources(self, platform: str | None = None, status: str | None = None, include: str | None = None, limit: int | None = None, cursor: str | None = None) -> api.SourceList:
        return api.SourcesApi(self._client).list_sources(platform, status, include, limit, cursor, _request_timeout=30)

    def get_source(self, id: str, include: str | None = None) -> api.Source:
        return api.SourcesApi(self._client).get_source(id, include, _request_timeout=30)

    def list_source_accounts(self, id: str, scope: str | None = None, search: str | None = None, limit: int | None = None, cursor: str | None = None) -> api.AccountList:
        return api.SourcesApi(self._client).list_source_accounts(id, scope, search, limit, cursor, _request_timeout=30)
