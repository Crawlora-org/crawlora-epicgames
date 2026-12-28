from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelEpicgamesTagsResponseDoc = TypedDict('ModelEpicgamesTagsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesTagsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesTagsResponse = TypedDict('ModelEpicgamesTagsResponse', {
    'Catalog': NotRequired[dict[str, Any]],
}, total=False)

ModelEpicgamesCatalogResponseDoc = TypedDict('ModelEpicgamesCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesCatalogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesCatalogResponse = TypedDict('ModelEpicgamesCatalogResponse', {
    'Catalog': NotRequired[dict[str, Any]],
}, total=False)

ModelEpicgamesSearchResponseDoc = TypedDict('ModelEpicgamesSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesSearchResponse = TypedDict('ModelEpicgamesSearchResponse', {
    'Catalog': NotRequired[dict[str, Any]],
}, total=False)

ModelEpicgamesContentResponseDoc = TypedDict('ModelEpicgamesContentResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesContentResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesContentResponse = TypedDict('ModelEpicgamesContentResponse', {
    'content': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'locale': NotRequired[str],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelEpicgamesRatingsResponseDoc = TypedDict('ModelEpicgamesRatingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesRatingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesRatingsResponse = TypedDict('ModelEpicgamesRatingsResponse', {
    'RatingsPolls': NotRequired[dict[str, Any]],
}, total=False)

ModelEpicgamesProductResponseDoc = TypedDict('ModelEpicgamesProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesProductResponse = TypedDict('ModelEpicgamesProductResponse', {
    'fetched_at': NotRequired[str],
    'locale': NotRequired[str],
    'product': NotRequired[dict[str, Any]],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelEpicgamesProductConfigResponseDoc = TypedDict('ModelEpicgamesProductConfigResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesProductConfigResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesProductConfigResponse = TypedDict('ModelEpicgamesProductConfigResponse', {
    'Product': NotRequired[dict[str, Any]],
}, total=False)

ModelEpicgamesOfferResponseDoc = TypedDict('ModelEpicgamesOfferResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesOfferResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesOfferResponse = TypedDict('ModelEpicgamesOfferResponse', {
    'Catalog': NotRequired[dict[str, Any]],
}, total=False)

ModelEpicgamesFreePromotionsResponseDoc = TypedDict('ModelEpicgamesFreePromotionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesPromotionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesPromotionsResponse = TypedDict('ModelEpicgamesPromotionsResponse', {
    'Catalog': NotRequired[dict[str, Any]],
}, total=False)

ModelEpicgamesExternalSearchResponseDoc = TypedDict('ModelEpicgamesExternalSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesExternalSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesExternalSearchResponse = TypedDict('ModelEpicgamesExternalSearchResponse', {
    'ExternalCatalog': NotRequired[dict[str, Any]],
}, total=False)

ModelEpicgamesContentListResponseDoc = TypedDict('ModelEpicgamesContentListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesContentListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesContentListResponse = TypedDict('ModelEpicgamesContentListResponse', {
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[dict[str, Any]]],
    'locale': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelEpicgamesCategoryResponseDoc = TypedDict('ModelEpicgamesCategoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesCategoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesCategoryResponse = TypedDict('ModelEpicgamesCategoryResponse', {
    'StoreCategory': NotRequired[dict[str, Any]],
}, total=False)

ModelEpicgamesAddonsResponseDoc = TypedDict('ModelEpicgamesAddonsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesAddonsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesAddonsResponse = TypedDict('ModelEpicgamesAddonsResponse', {
    'Catalog': NotRequired[dict[str, Any]],
}, total=False)

ModelEpicgamesAchievementsResponseDoc = TypedDict('ModelEpicgamesAchievementsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEpicgamesAchievementsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEpicgamesAchievementsResponse = TypedDict('ModelEpicgamesAchievementsResponse', {
    'Achievement': NotRequired[dict[str, Any]],
}, total=False)

EpicgamesAchievementsResponse = ModelEpicgamesAchievementsResponseDoc
EpicgamesAchievementsParams = TypedDict('EpicgamesAchievementsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesAddonsResponse = ModelEpicgamesAddonsResponseDoc
EpicgamesAddonsParams = TypedDict('EpicgamesAddonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'namespace': Required[str],
    'categories': NotRequired[str],
    'sortBy': NotRequired[Literal['releaseDate', 'title', 'currentPrice', 'creationDate', 'effectiveDate', 'viewableDate', 'lastModifiedDate']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'count': NotRequired[int],
    'country': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesBundleResponse = ModelEpicgamesContentResponseDoc
EpicgamesBundleParams = TypedDict('EpicgamesBundleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesBundlesResponse = ModelEpicgamesContentListResponseDoc
EpicgamesBundlesParams = TypedDict('EpicgamesBundlesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesCatalogItemResponse = ModelEpicgamesCatalogResponseDoc
EpicgamesCatalogItemParams = TypedDict('EpicgamesCatalogItemParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'namespace': Required[str],
    'id': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesCategoriesResponse = ModelEpicgamesContentListResponseDoc
EpicgamesCategoriesParams = TypedDict('EpicgamesCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesCategoryResponse = ModelEpicgamesCategoryResponseDoc
EpicgamesCategoryParams = TypedDict('EpicgamesCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesCountryResponse = ModelEpicgamesCatalogResponseDoc
EpicgamesCountryParams = TypedDict('EpicgamesCountryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': Required[str],
    'currency': NotRequired[str],
}, total=False)

EpicgamesEventResponse = ModelEpicgamesContentResponseDoc
EpicgamesEventParams = TypedDict('EpicgamesEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesEventsResponse = ModelEpicgamesContentListResponseDoc
EpicgamesEventsParams = TypedDict('EpicgamesEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesExternalSearchResponse = ModelEpicgamesExternalSearchResponseDoc
EpicgamesExternalSearchParams = TypedDict('EpicgamesExternalSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)

EpicgamesFreePromotionsResponse = ModelEpicgamesFreePromotionsResponseDoc
EpicgamesFreePromotionsParams = TypedDict('EpicgamesFreePromotionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

EpicgamesNamespaceResponse = ModelEpicgamesCatalogResponseDoc
EpicgamesNamespaceParams = TypedDict('EpicgamesNamespaceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'namespace': Required[str],
}, total=False)

EpicgamesNewsResponse = ModelEpicgamesContentResponseDoc
EpicgamesNewsParams = TypedDict('EpicgamesNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
    'category': NotRequired[Literal['Launcher', 'News', 'fortnite']],
    'count': NotRequired[int],
    'start': NotRequired[int],
}, total=False)

EpicgamesOfferResponse = ModelEpicgamesOfferResponseDoc
EpicgamesOfferParams = TypedDict('EpicgamesOfferParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'namespace': Required[str],
    'id': Required[str],
    'country': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesProductConfigResponse = ModelEpicgamesProductConfigResponseDoc
EpicgamesProductConfigParams = TypedDict('EpicgamesProductConfigParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesProductResponse = ModelEpicgamesProductResponseDoc
EpicgamesProductParams = TypedDict('EpicgamesProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesRatingsResponse = ModelEpicgamesRatingsResponseDoc
EpicgamesRatingsParams = TypedDict('EpicgamesRatingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesSaleResponse = ModelEpicgamesContentResponseDoc
EpicgamesSaleParams = TypedDict('EpicgamesSaleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesSalesResponse = ModelEpicgamesContentResponseDoc
EpicgamesSalesParams = TypedDict('EpicgamesSalesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesSearchResponse = ModelEpicgamesSearchResponseDoc
EpicgamesSearchParams = TypedDict('EpicgamesSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keywords': NotRequired[str],
    'category': NotRequired[str],
    'tag': NotRequired[str],
    'namespace': NotRequired[str],
    'sortBy': NotRequired[Literal['releaseDate', 'title', 'currentPrice', 'creationDate', 'effectiveDate', 'viewableDate', 'lastModifiedDate']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'onSale': NotRequired[bool],
    'freeGame': NotRequired[bool],
    'count': NotRequired[int],
    'start': NotRequired[int],
    'country': NotRequired[str],
    'allowCountries': NotRequired[str],
    'locale': NotRequired[str],
    'offerType': NotRequired[Literal['BASE_GAME', 'ADD_ON', 'DLC', 'EDITION', 'BUNDLE', 'DYNAMIC_BUNDLE', 'VIRTUAL_CURRENCY', 'OTHERS']],
    'comingSoon': NotRequired[bool],
    'priceRange': NotRequired[str],
    'itemNs': NotRequired[str],
    'releaseDate': NotRequired[str],
    'effectiveDate': NotRequired[str],
}, total=False)

EpicgamesSubItemsResponse = ModelEpicgamesCatalogResponseDoc
EpicgamesSubItemsParams = TypedDict('EpicgamesSubItemsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'namespace': Required[str],
    'id': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesTagsResponse = ModelEpicgamesTagsResponseDoc
EpicgamesTagsParams = TypedDict('EpicgamesTagsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group': NotRequired[str],
    'namespace': NotRequired[str],
    'locale': NotRequired[str],
    'sortBy': NotRequired[Literal['referenceCount', 'name']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)

class EpicgamesGroup:
    @overload
    def achievements(self, **params: Unpack[EpicgamesAchievementsStreamParams]) -> BinaryIO: ...
    @overload
    def achievements(self, **params: Unpack[EpicgamesAchievementsTextResponseParams]) -> str: ...
    @overload
    def achievements(self, **params: Unpack[EpicgamesAchievementsDefaultParams]) -> EpicgamesAchievementsResponse: ...
    @overload
    def addons(self, **params: Unpack[EpicgamesAddonsStreamParams]) -> BinaryIO: ...
    @overload
    def addons(self, **params: Unpack[EpicgamesAddonsTextResponseParams]) -> str: ...
    @overload
    def addons(self, **params: Unpack[EpicgamesAddonsDefaultParams]) -> EpicgamesAddonsResponse: ...
    @overload
    def bundle(self, **params: Unpack[EpicgamesBundleStreamParams]) -> BinaryIO: ...
    @overload
    def bundle(self, **params: Unpack[EpicgamesBundleTextResponseParams]) -> str: ...
    @overload
    def bundle(self, **params: Unpack[EpicgamesBundleDefaultParams]) -> EpicgamesBundleResponse: ...
    @overload
    def bundles(self, **params: Unpack[EpicgamesBundlesStreamParams]) -> BinaryIO: ...
    @overload
    def bundles(self, **params: Unpack[EpicgamesBundlesTextResponseParams]) -> str: ...
    @overload
    def bundles(self, **params: Unpack[EpicgamesBundlesDefaultParams]) -> EpicgamesBundlesResponse: ...
    @overload
    def catalog_item(self, **params: Unpack[EpicgamesCatalogItemStreamParams]) -> BinaryIO: ...
    @overload
    def catalog_item(self, **params: Unpack[EpicgamesCatalogItemTextResponseParams]) -> str: ...
    @overload
    def catalog_item(self, **params: Unpack[EpicgamesCatalogItemDefaultParams]) -> EpicgamesCatalogItemResponse: ...
    @overload
    def categories(self, **params: Unpack[EpicgamesCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[EpicgamesCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[EpicgamesCategoriesDefaultParams]) -> EpicgamesCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[EpicgamesCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[EpicgamesCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[EpicgamesCategoryDefaultParams]) -> EpicgamesCategoryResponse: ...
    @overload
    def country(self, **params: Unpack[EpicgamesCountryStreamParams]) -> BinaryIO: ...
    @overload
    def country(self, **params: Unpack[EpicgamesCountryTextResponseParams]) -> str: ...
    @overload
    def country(self, **params: Unpack[EpicgamesCountryDefaultParams]) -> EpicgamesCountryResponse: ...
    @overload
    def event(self, **params: Unpack[EpicgamesEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[EpicgamesEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[EpicgamesEventDefaultParams]) -> EpicgamesEventResponse: ...
    @overload
    def events(self, **params: Unpack[EpicgamesEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[EpicgamesEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[EpicgamesEventsDefaultParams]) -> EpicgamesEventsResponse: ...
    @overload
    def external_search(self, **params: Unpack[EpicgamesExternalSearchStreamParams]) -> BinaryIO: ...
    @overload
    def external_search(self, **params: Unpack[EpicgamesExternalSearchTextResponseParams]) -> str: ...
    @overload
    def external_search(self, **params: Unpack[EpicgamesExternalSearchDefaultParams]) -> EpicgamesExternalSearchResponse: ...
    @overload
    def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsStreamParams]) -> BinaryIO: ...
    @overload
    def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsTextResponseParams]) -> str: ...
    @overload
    def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsDefaultParams]) -> EpicgamesFreePromotionsResponse: ...
    @overload
    def namespace(self, **params: Unpack[EpicgamesNamespaceStreamParams]) -> BinaryIO: ...
    @overload
    def namespace(self, **params: Unpack[EpicgamesNamespaceTextResponseParams]) -> str: ...
    @overload
    def namespace(self, **params: Unpack[EpicgamesNamespaceDefaultParams]) -> EpicgamesNamespaceResponse: ...
    @overload
    def news(self, **params: Unpack[EpicgamesNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[EpicgamesNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[EpicgamesNewsDefaultParams]) -> EpicgamesNewsResponse: ...
    @overload
    def offer(self, **params: Unpack[EpicgamesOfferStreamParams]) -> BinaryIO: ...
    @overload
    def offer(self, **params: Unpack[EpicgamesOfferTextResponseParams]) -> str: ...
    @overload
    def offer(self, **params: Unpack[EpicgamesOfferDefaultParams]) -> EpicgamesOfferResponse: ...
    @overload
    def product_config(self, **params: Unpack[EpicgamesProductConfigStreamParams]) -> BinaryIO: ...
    @overload
    def product_config(self, **params: Unpack[EpicgamesProductConfigTextResponseParams]) -> str: ...
    @overload
    def product_config(self, **params: Unpack[EpicgamesProductConfigDefaultParams]) -> EpicgamesProductConfigResponse: ...
    @overload
    def product(self, **params: Unpack[EpicgamesProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[EpicgamesProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[EpicgamesProductDefaultParams]) -> EpicgamesProductResponse: ...
    @overload
    def ratings(self, **params: Unpack[EpicgamesRatingsStreamParams]) -> BinaryIO: ...
    @overload
    def ratings(self, **params: Unpack[EpicgamesRatingsTextResponseParams]) -> str: ...
    @overload
    def ratings(self, **params: Unpack[EpicgamesRatingsDefaultParams]) -> EpicgamesRatingsResponse: ...
    @overload
    def sale(self, **params: Unpack[EpicgamesSaleStreamParams]) -> BinaryIO: ...
    @overload
    def sale(self, **params: Unpack[EpicgamesSaleTextResponseParams]) -> str: ...
    @overload
    def sale(self, **params: Unpack[EpicgamesSaleDefaultParams]) -> EpicgamesSaleResponse: ...
    @overload
    def sales(self, **params: Unpack[EpicgamesSalesStreamParams]) -> BinaryIO: ...
    @overload
    def sales(self, **params: Unpack[EpicgamesSalesTextResponseParams]) -> str: ...
    @overload
    def sales(self, **params: Unpack[EpicgamesSalesDefaultParams]) -> EpicgamesSalesResponse: ...
    @overload
    def search(self, **params: Unpack[EpicgamesSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[EpicgamesSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[EpicgamesSearchDefaultParams]) -> EpicgamesSearchResponse: ...
    @overload
    def sub_items(self, **params: Unpack[EpicgamesSubItemsStreamParams]) -> BinaryIO: ...
    @overload
    def sub_items(self, **params: Unpack[EpicgamesSubItemsTextResponseParams]) -> str: ...
    @overload
    def sub_items(self, **params: Unpack[EpicgamesSubItemsDefaultParams]) -> EpicgamesSubItemsResponse: ...
    @overload
    def tags(self, **params: Unpack[EpicgamesTagsStreamParams]) -> BinaryIO: ...
    @overload
    def tags(self, **params: Unpack[EpicgamesTagsTextResponseParams]) -> str: ...
    @overload
    def tags(self, **params: Unpack[EpicgamesTagsDefaultParams]) -> EpicgamesTagsResponse: ...

OperationId = Literal[
    'epicgames-achievements',
    'epicgames-addons',
    'epicgames-bundle',
    'epicgames-bundles',
    'epicgames-catalog-item',
    'epicgames-categories',
    'epicgames-category',
    'epicgames-country',
    'epicgames-event',
    'epicgames-events',
    'epicgames-external-search',
    'epicgames-free-promotions',
    'epicgames-namespace',
    'epicgames-news',
    'epicgames-offer',
    'epicgames-product-config',
    'epicgames-product',
    'epicgames-ratings',
    'epicgames-sale',
    'epicgames-sales',
    'epicgames-search',
    'epicgames-sub-items',
    'epicgames-tags',
]

class CrawloraClient:
    epicgames: EpicgamesGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-achievements'],
        params: EpicgamesAchievementsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesAchievementsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-addons'],
        params: EpicgamesAddonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesAddonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-bundle'],
        params: EpicgamesBundleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesBundleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-bundles'],
        params: EpicgamesBundlesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesBundlesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-catalog-item'],
        params: EpicgamesCatalogItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesCatalogItemResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-categories'],
        params: EpicgamesCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-category'],
        params: EpicgamesCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-country'],
        params: EpicgamesCountryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesCountryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-event'],
        params: EpicgamesEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-events'],
        params: EpicgamesEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-external-search'],
        params: EpicgamesExternalSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesExternalSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-free-promotions'],
        params: EpicgamesFreePromotionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesFreePromotionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-namespace'],
        params: EpicgamesNamespaceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesNamespaceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-news'],
        params: EpicgamesNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-offer'],
        params: EpicgamesOfferParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesOfferResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-product-config'],
        params: EpicgamesProductConfigParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesProductConfigResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-product'],
        params: EpicgamesProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-ratings'],
        params: EpicgamesRatingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesRatingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-sale'],
        params: EpicgamesSaleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesSaleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-sales'],
        params: EpicgamesSalesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesSalesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-search'],
        params: EpicgamesSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-sub-items'],
        params: EpicgamesSubItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesSubItemsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['epicgames-tags'],
        params: EpicgamesTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesTagsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-achievements'],
        params: EpicgamesAchievementsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesAchievementsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-addons'],
        params: EpicgamesAddonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesAddonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-bundle'],
        params: EpicgamesBundleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesBundleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-bundles'],
        params: EpicgamesBundlesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesBundlesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-catalog-item'],
        params: EpicgamesCatalogItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesCatalogItemResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-categories'],
        params: EpicgamesCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-category'],
        params: EpicgamesCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-country'],
        params: EpicgamesCountryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesCountryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-event'],
        params: EpicgamesEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-events'],
        params: EpicgamesEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-external-search'],
        params: EpicgamesExternalSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesExternalSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-free-promotions'],
        params: EpicgamesFreePromotionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesFreePromotionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-namespace'],
        params: EpicgamesNamespaceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesNamespaceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-news'],
        params: EpicgamesNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-offer'],
        params: EpicgamesOfferParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesOfferResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-product-config'],
        params: EpicgamesProductConfigParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesProductConfigResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-product'],
        params: EpicgamesProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-ratings'],
        params: EpicgamesRatingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesRatingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-sale'],
        params: EpicgamesSaleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesSaleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-sales'],
        params: EpicgamesSalesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesSalesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-search'],
        params: EpicgamesSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-sub-items'],
        params: EpicgamesSubItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesSubItemsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['epicgames-tags'],
        params: EpicgamesTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EpicgamesTagsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class EpicGamesClient(CrawloraClient):
    def __enter__(self) -> EpicGamesClient: ...
    @overload
    def achievements(self, **params: Unpack[EpicgamesAchievementsStreamParams]) -> BinaryIO: ...
    @overload
    def achievements(self, **params: Unpack[EpicgamesAchievementsTextResponseParams]) -> str: ...
    @overload
    def achievements(self, **params: Unpack[EpicgamesAchievementsDefaultParams]) -> EpicgamesAchievementsResponse: ...
    @overload
    def addons(self, **params: Unpack[EpicgamesAddonsStreamParams]) -> BinaryIO: ...
    @overload
    def addons(self, **params: Unpack[EpicgamesAddonsTextResponseParams]) -> str: ...
    @overload
    def addons(self, **params: Unpack[EpicgamesAddonsDefaultParams]) -> EpicgamesAddonsResponse: ...
    @overload
    def bundle(self, **params: Unpack[EpicgamesBundleStreamParams]) -> BinaryIO: ...
    @overload
    def bundle(self, **params: Unpack[EpicgamesBundleTextResponseParams]) -> str: ...
    @overload
    def bundle(self, **params: Unpack[EpicgamesBundleDefaultParams]) -> EpicgamesBundleResponse: ...
    @overload
    def bundles(self, **params: Unpack[EpicgamesBundlesStreamParams]) -> BinaryIO: ...
    @overload
    def bundles(self, **params: Unpack[EpicgamesBundlesTextResponseParams]) -> str: ...
    @overload
    def bundles(self, **params: Unpack[EpicgamesBundlesDefaultParams]) -> EpicgamesBundlesResponse: ...
    @overload
    def catalog_item(self, **params: Unpack[EpicgamesCatalogItemStreamParams]) -> BinaryIO: ...
    @overload
    def catalog_item(self, **params: Unpack[EpicgamesCatalogItemTextResponseParams]) -> str: ...
    @overload
    def catalog_item(self, **params: Unpack[EpicgamesCatalogItemDefaultParams]) -> EpicgamesCatalogItemResponse: ...
    @overload
    def categories(self, **params: Unpack[EpicgamesCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[EpicgamesCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[EpicgamesCategoriesDefaultParams]) -> EpicgamesCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[EpicgamesCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[EpicgamesCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[EpicgamesCategoryDefaultParams]) -> EpicgamesCategoryResponse: ...
    @overload
    def country(self, **params: Unpack[EpicgamesCountryStreamParams]) -> BinaryIO: ...
    @overload
    def country(self, **params: Unpack[EpicgamesCountryTextResponseParams]) -> str: ...
    @overload
    def country(self, **params: Unpack[EpicgamesCountryDefaultParams]) -> EpicgamesCountryResponse: ...
    @overload
    def event(self, **params: Unpack[EpicgamesEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[EpicgamesEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[EpicgamesEventDefaultParams]) -> EpicgamesEventResponse: ...
    @overload
    def events(self, **params: Unpack[EpicgamesEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[EpicgamesEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[EpicgamesEventsDefaultParams]) -> EpicgamesEventsResponse: ...
    @overload
    def external_search(self, **params: Unpack[EpicgamesExternalSearchStreamParams]) -> BinaryIO: ...
    @overload
    def external_search(self, **params: Unpack[EpicgamesExternalSearchTextResponseParams]) -> str: ...
    @overload
    def external_search(self, **params: Unpack[EpicgamesExternalSearchDefaultParams]) -> EpicgamesExternalSearchResponse: ...
    @overload
    def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsStreamParams]) -> BinaryIO: ...
    @overload
    def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsTextResponseParams]) -> str: ...
    @overload
    def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsDefaultParams]) -> EpicgamesFreePromotionsResponse: ...
    @overload
    def namespace(self, **params: Unpack[EpicgamesNamespaceStreamParams]) -> BinaryIO: ...
    @overload
    def namespace(self, **params: Unpack[EpicgamesNamespaceTextResponseParams]) -> str: ...
    @overload
    def namespace(self, **params: Unpack[EpicgamesNamespaceDefaultParams]) -> EpicgamesNamespaceResponse: ...
    @overload
    def news(self, **params: Unpack[EpicgamesNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[EpicgamesNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[EpicgamesNewsDefaultParams]) -> EpicgamesNewsResponse: ...
    @overload
    def offer(self, **params: Unpack[EpicgamesOfferStreamParams]) -> BinaryIO: ...
    @overload
    def offer(self, **params: Unpack[EpicgamesOfferTextResponseParams]) -> str: ...
    @overload
    def offer(self, **params: Unpack[EpicgamesOfferDefaultParams]) -> EpicgamesOfferResponse: ...
    @overload
    def product_config(self, **params: Unpack[EpicgamesProductConfigStreamParams]) -> BinaryIO: ...
    @overload
    def product_config(self, **params: Unpack[EpicgamesProductConfigTextResponseParams]) -> str: ...
    @overload
    def product_config(self, **params: Unpack[EpicgamesProductConfigDefaultParams]) -> EpicgamesProductConfigResponse: ...
    @overload
    def product(self, **params: Unpack[EpicgamesProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[EpicgamesProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[EpicgamesProductDefaultParams]) -> EpicgamesProductResponse: ...
    @overload
    def ratings(self, **params: Unpack[EpicgamesRatingsStreamParams]) -> BinaryIO: ...
    @overload
    def ratings(self, **params: Unpack[EpicgamesRatingsTextResponseParams]) -> str: ...
    @overload
    def ratings(self, **params: Unpack[EpicgamesRatingsDefaultParams]) -> EpicgamesRatingsResponse: ...
    @overload
    def sale(self, **params: Unpack[EpicgamesSaleStreamParams]) -> BinaryIO: ...
    @overload
    def sale(self, **params: Unpack[EpicgamesSaleTextResponseParams]) -> str: ...
    @overload
    def sale(self, **params: Unpack[EpicgamesSaleDefaultParams]) -> EpicgamesSaleResponse: ...
    @overload
    def sales(self, **params: Unpack[EpicgamesSalesStreamParams]) -> BinaryIO: ...
    @overload
    def sales(self, **params: Unpack[EpicgamesSalesTextResponseParams]) -> str: ...
    @overload
    def sales(self, **params: Unpack[EpicgamesSalesDefaultParams]) -> EpicgamesSalesResponse: ...
    @overload
    def search(self, **params: Unpack[EpicgamesSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[EpicgamesSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[EpicgamesSearchDefaultParams]) -> EpicgamesSearchResponse: ...
    @overload
    def sub_items(self, **params: Unpack[EpicgamesSubItemsStreamParams]) -> BinaryIO: ...
    @overload
    def sub_items(self, **params: Unpack[EpicgamesSubItemsTextResponseParams]) -> str: ...
    @overload
    def sub_items(self, **params: Unpack[EpicgamesSubItemsDefaultParams]) -> EpicgamesSubItemsResponse: ...
    @overload
    def tags(self, **params: Unpack[EpicgamesTagsStreamParams]) -> BinaryIO: ...
    @overload
    def tags(self, **params: Unpack[EpicgamesTagsTextResponseParams]) -> str: ...
    @overload
    def tags(self, **params: Unpack[EpicgamesTagsDefaultParams]) -> EpicgamesTagsResponse: ...

class AsyncEpicGamesClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncEpicGamesClient: ...
    epicgames: _AsyncEpicgamesGroup
    @overload
    async def achievements(self, **params: Unpack[EpicgamesAchievementsStreamParams]) -> BinaryIO: ...
    @overload
    async def achievements(self, **params: Unpack[EpicgamesAchievementsTextResponseParams]) -> str: ...
    @overload
    async def achievements(self, **params: Unpack[EpicgamesAchievementsDefaultParams]) -> EpicgamesAchievementsResponse: ...
    @overload
    async def addons(self, **params: Unpack[EpicgamesAddonsStreamParams]) -> BinaryIO: ...
    @overload
    async def addons(self, **params: Unpack[EpicgamesAddonsTextResponseParams]) -> str: ...
    @overload
    async def addons(self, **params: Unpack[EpicgamesAddonsDefaultParams]) -> EpicgamesAddonsResponse: ...
    @overload
    async def bundle(self, **params: Unpack[EpicgamesBundleStreamParams]) -> BinaryIO: ...
    @overload
    async def bundle(self, **params: Unpack[EpicgamesBundleTextResponseParams]) -> str: ...
    @overload
    async def bundle(self, **params: Unpack[EpicgamesBundleDefaultParams]) -> EpicgamesBundleResponse: ...
    @overload
    async def bundles(self, **params: Unpack[EpicgamesBundlesStreamParams]) -> BinaryIO: ...
    @overload
    async def bundles(self, **params: Unpack[EpicgamesBundlesTextResponseParams]) -> str: ...
    @overload
    async def bundles(self, **params: Unpack[EpicgamesBundlesDefaultParams]) -> EpicgamesBundlesResponse: ...
    @overload
    async def catalog_item(self, **params: Unpack[EpicgamesCatalogItemStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog_item(self, **params: Unpack[EpicgamesCatalogItemTextResponseParams]) -> str: ...
    @overload
    async def catalog_item(self, **params: Unpack[EpicgamesCatalogItemDefaultParams]) -> EpicgamesCatalogItemResponse: ...
    @overload
    async def categories(self, **params: Unpack[EpicgamesCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[EpicgamesCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[EpicgamesCategoriesDefaultParams]) -> EpicgamesCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[EpicgamesCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[EpicgamesCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[EpicgamesCategoryDefaultParams]) -> EpicgamesCategoryResponse: ...
    @overload
    async def country(self, **params: Unpack[EpicgamesCountryStreamParams]) -> BinaryIO: ...
    @overload
    async def country(self, **params: Unpack[EpicgamesCountryTextResponseParams]) -> str: ...
    @overload
    async def country(self, **params: Unpack[EpicgamesCountryDefaultParams]) -> EpicgamesCountryResponse: ...
    @overload
    async def event(self, **params: Unpack[EpicgamesEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[EpicgamesEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[EpicgamesEventDefaultParams]) -> EpicgamesEventResponse: ...
    @overload
    async def events(self, **params: Unpack[EpicgamesEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[EpicgamesEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[EpicgamesEventsDefaultParams]) -> EpicgamesEventsResponse: ...
    @overload
    async def external_search(self, **params: Unpack[EpicgamesExternalSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def external_search(self, **params: Unpack[EpicgamesExternalSearchTextResponseParams]) -> str: ...
    @overload
    async def external_search(self, **params: Unpack[EpicgamesExternalSearchDefaultParams]) -> EpicgamesExternalSearchResponse: ...
    @overload
    async def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsStreamParams]) -> BinaryIO: ...
    @overload
    async def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsTextResponseParams]) -> str: ...
    @overload
    async def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsDefaultParams]) -> EpicgamesFreePromotionsResponse: ...
    @overload
    async def namespace(self, **params: Unpack[EpicgamesNamespaceStreamParams]) -> BinaryIO: ...
    @overload
    async def namespace(self, **params: Unpack[EpicgamesNamespaceTextResponseParams]) -> str: ...
    @overload
    async def namespace(self, **params: Unpack[EpicgamesNamespaceDefaultParams]) -> EpicgamesNamespaceResponse: ...
    @overload
    async def news(self, **params: Unpack[EpicgamesNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[EpicgamesNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[EpicgamesNewsDefaultParams]) -> EpicgamesNewsResponse: ...
    @overload
    async def offer(self, **params: Unpack[EpicgamesOfferStreamParams]) -> BinaryIO: ...
    @overload
    async def offer(self, **params: Unpack[EpicgamesOfferTextResponseParams]) -> str: ...
    @overload
    async def offer(self, **params: Unpack[EpicgamesOfferDefaultParams]) -> EpicgamesOfferResponse: ...
    @overload
    async def product_config(self, **params: Unpack[EpicgamesProductConfigStreamParams]) -> BinaryIO: ...
    @overload
    async def product_config(self, **params: Unpack[EpicgamesProductConfigTextResponseParams]) -> str: ...
    @overload
    async def product_config(self, **params: Unpack[EpicgamesProductConfigDefaultParams]) -> EpicgamesProductConfigResponse: ...
    @overload
    async def product(self, **params: Unpack[EpicgamesProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[EpicgamesProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[EpicgamesProductDefaultParams]) -> EpicgamesProductResponse: ...
    @overload
    async def ratings(self, **params: Unpack[EpicgamesRatingsStreamParams]) -> BinaryIO: ...
    @overload
    async def ratings(self, **params: Unpack[EpicgamesRatingsTextResponseParams]) -> str: ...
    @overload
    async def ratings(self, **params: Unpack[EpicgamesRatingsDefaultParams]) -> EpicgamesRatingsResponse: ...
    @overload
    async def sale(self, **params: Unpack[EpicgamesSaleStreamParams]) -> BinaryIO: ...
    @overload
    async def sale(self, **params: Unpack[EpicgamesSaleTextResponseParams]) -> str: ...
    @overload
    async def sale(self, **params: Unpack[EpicgamesSaleDefaultParams]) -> EpicgamesSaleResponse: ...
    @overload
    async def sales(self, **params: Unpack[EpicgamesSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def sales(self, **params: Unpack[EpicgamesSalesTextResponseParams]) -> str: ...
    @overload
    async def sales(self, **params: Unpack[EpicgamesSalesDefaultParams]) -> EpicgamesSalesResponse: ...
    @overload
    async def search(self, **params: Unpack[EpicgamesSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[EpicgamesSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[EpicgamesSearchDefaultParams]) -> EpicgamesSearchResponse: ...
    @overload
    async def sub_items(self, **params: Unpack[EpicgamesSubItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def sub_items(self, **params: Unpack[EpicgamesSubItemsTextResponseParams]) -> str: ...
    @overload
    async def sub_items(self, **params: Unpack[EpicgamesSubItemsDefaultParams]) -> EpicgamesSubItemsResponse: ...
    @overload
    async def tags(self, **params: Unpack[EpicgamesTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def tags(self, **params: Unpack[EpicgamesTagsTextResponseParams]) -> str: ...
    @overload
    async def tags(self, **params: Unpack[EpicgamesTagsDefaultParams]) -> EpicgamesTagsResponse: ...

class _AsyncEpicgamesGroup:
    @overload
    async def achievements(self, **params: Unpack[EpicgamesAchievementsStreamParams]) -> BinaryIO: ...
    @overload
    async def achievements(self, **params: Unpack[EpicgamesAchievementsTextResponseParams]) -> str: ...
    @overload
    async def achievements(self, **params: Unpack[EpicgamesAchievementsDefaultParams]) -> EpicgamesAchievementsResponse: ...
    @overload
    async def addons(self, **params: Unpack[EpicgamesAddonsStreamParams]) -> BinaryIO: ...
    @overload
    async def addons(self, **params: Unpack[EpicgamesAddonsTextResponseParams]) -> str: ...
    @overload
    async def addons(self, **params: Unpack[EpicgamesAddonsDefaultParams]) -> EpicgamesAddonsResponse: ...
    @overload
    async def bundle(self, **params: Unpack[EpicgamesBundleStreamParams]) -> BinaryIO: ...
    @overload
    async def bundle(self, **params: Unpack[EpicgamesBundleTextResponseParams]) -> str: ...
    @overload
    async def bundle(self, **params: Unpack[EpicgamesBundleDefaultParams]) -> EpicgamesBundleResponse: ...
    @overload
    async def bundles(self, **params: Unpack[EpicgamesBundlesStreamParams]) -> BinaryIO: ...
    @overload
    async def bundles(self, **params: Unpack[EpicgamesBundlesTextResponseParams]) -> str: ...
    @overload
    async def bundles(self, **params: Unpack[EpicgamesBundlesDefaultParams]) -> EpicgamesBundlesResponse: ...
    @overload
    async def catalog_item(self, **params: Unpack[EpicgamesCatalogItemStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog_item(self, **params: Unpack[EpicgamesCatalogItemTextResponseParams]) -> str: ...
    @overload
    async def catalog_item(self, **params: Unpack[EpicgamesCatalogItemDefaultParams]) -> EpicgamesCatalogItemResponse: ...
    @overload
    async def categories(self, **params: Unpack[EpicgamesCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[EpicgamesCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[EpicgamesCategoriesDefaultParams]) -> EpicgamesCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[EpicgamesCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[EpicgamesCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[EpicgamesCategoryDefaultParams]) -> EpicgamesCategoryResponse: ...
    @overload
    async def country(self, **params: Unpack[EpicgamesCountryStreamParams]) -> BinaryIO: ...
    @overload
    async def country(self, **params: Unpack[EpicgamesCountryTextResponseParams]) -> str: ...
    @overload
    async def country(self, **params: Unpack[EpicgamesCountryDefaultParams]) -> EpicgamesCountryResponse: ...
    @overload
    async def event(self, **params: Unpack[EpicgamesEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[EpicgamesEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[EpicgamesEventDefaultParams]) -> EpicgamesEventResponse: ...
    @overload
    async def events(self, **params: Unpack[EpicgamesEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[EpicgamesEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[EpicgamesEventsDefaultParams]) -> EpicgamesEventsResponse: ...
    @overload
    async def external_search(self, **params: Unpack[EpicgamesExternalSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def external_search(self, **params: Unpack[EpicgamesExternalSearchTextResponseParams]) -> str: ...
    @overload
    async def external_search(self, **params: Unpack[EpicgamesExternalSearchDefaultParams]) -> EpicgamesExternalSearchResponse: ...
    @overload
    async def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsStreamParams]) -> BinaryIO: ...
    @overload
    async def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsTextResponseParams]) -> str: ...
    @overload
    async def free_promotions(self, **params: Unpack[EpicgamesFreePromotionsDefaultParams]) -> EpicgamesFreePromotionsResponse: ...
    @overload
    async def namespace(self, **params: Unpack[EpicgamesNamespaceStreamParams]) -> BinaryIO: ...
    @overload
    async def namespace(self, **params: Unpack[EpicgamesNamespaceTextResponseParams]) -> str: ...
    @overload
    async def namespace(self, **params: Unpack[EpicgamesNamespaceDefaultParams]) -> EpicgamesNamespaceResponse: ...
    @overload
    async def news(self, **params: Unpack[EpicgamesNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[EpicgamesNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[EpicgamesNewsDefaultParams]) -> EpicgamesNewsResponse: ...
    @overload
    async def offer(self, **params: Unpack[EpicgamesOfferStreamParams]) -> BinaryIO: ...
    @overload
    async def offer(self, **params: Unpack[EpicgamesOfferTextResponseParams]) -> str: ...
    @overload
    async def offer(self, **params: Unpack[EpicgamesOfferDefaultParams]) -> EpicgamesOfferResponse: ...
    @overload
    async def product_config(self, **params: Unpack[EpicgamesProductConfigStreamParams]) -> BinaryIO: ...
    @overload
    async def product_config(self, **params: Unpack[EpicgamesProductConfigTextResponseParams]) -> str: ...
    @overload
    async def product_config(self, **params: Unpack[EpicgamesProductConfigDefaultParams]) -> EpicgamesProductConfigResponse: ...
    @overload
    async def product(self, **params: Unpack[EpicgamesProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[EpicgamesProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[EpicgamesProductDefaultParams]) -> EpicgamesProductResponse: ...
    @overload
    async def ratings(self, **params: Unpack[EpicgamesRatingsStreamParams]) -> BinaryIO: ...
    @overload
    async def ratings(self, **params: Unpack[EpicgamesRatingsTextResponseParams]) -> str: ...
    @overload
    async def ratings(self, **params: Unpack[EpicgamesRatingsDefaultParams]) -> EpicgamesRatingsResponse: ...
    @overload
    async def sale(self, **params: Unpack[EpicgamesSaleStreamParams]) -> BinaryIO: ...
    @overload
    async def sale(self, **params: Unpack[EpicgamesSaleTextResponseParams]) -> str: ...
    @overload
    async def sale(self, **params: Unpack[EpicgamesSaleDefaultParams]) -> EpicgamesSaleResponse: ...
    @overload
    async def sales(self, **params: Unpack[EpicgamesSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def sales(self, **params: Unpack[EpicgamesSalesTextResponseParams]) -> str: ...
    @overload
    async def sales(self, **params: Unpack[EpicgamesSalesDefaultParams]) -> EpicgamesSalesResponse: ...
    @overload
    async def search(self, **params: Unpack[EpicgamesSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[EpicgamesSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[EpicgamesSearchDefaultParams]) -> EpicgamesSearchResponse: ...
    @overload
    async def sub_items(self, **params: Unpack[EpicgamesSubItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def sub_items(self, **params: Unpack[EpicgamesSubItemsTextResponseParams]) -> str: ...
    @overload
    async def sub_items(self, **params: Unpack[EpicgamesSubItemsDefaultParams]) -> EpicgamesSubItemsResponse: ...
    @overload
    async def tags(self, **params: Unpack[EpicgamesTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def tags(self, **params: Unpack[EpicgamesTagsTextResponseParams]) -> str: ...
    @overload
    async def tags(self, **params: Unpack[EpicgamesTagsDefaultParams]) -> EpicgamesTagsResponse: ...

EpicgamesAchievementsDefaultParams = TypedDict('EpicgamesAchievementsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesAchievementsTextResponseParams = TypedDict('EpicgamesAchievementsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesAchievementsStreamParams = TypedDict('EpicgamesAchievementsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesAddonsDefaultParams = TypedDict('EpicgamesAddonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'namespace': Required[str],
    'categories': NotRequired[str],
    'sortBy': NotRequired[Literal['releaseDate', 'title', 'currentPrice', 'creationDate', 'effectiveDate', 'viewableDate', 'lastModifiedDate']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'count': NotRequired[int],
    'country': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesAddonsTextResponseParams = TypedDict('EpicgamesAddonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'namespace': Required[str],
    'categories': NotRequired[str],
    'sortBy': NotRequired[Literal['releaseDate', 'title', 'currentPrice', 'creationDate', 'effectiveDate', 'viewableDate', 'lastModifiedDate']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'count': NotRequired[int],
    'country': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesAddonsStreamParams = TypedDict('EpicgamesAddonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'namespace': Required[str],
    'categories': NotRequired[str],
    'sortBy': NotRequired[Literal['releaseDate', 'title', 'currentPrice', 'creationDate', 'effectiveDate', 'viewableDate', 'lastModifiedDate']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'count': NotRequired[int],
    'country': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesBundleDefaultParams = TypedDict('EpicgamesBundleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesBundleTextResponseParams = TypedDict('EpicgamesBundleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesBundleStreamParams = TypedDict('EpicgamesBundleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesBundlesDefaultParams = TypedDict('EpicgamesBundlesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesBundlesTextResponseParams = TypedDict('EpicgamesBundlesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesBundlesStreamParams = TypedDict('EpicgamesBundlesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesCatalogItemDefaultParams = TypedDict('EpicgamesCatalogItemDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'namespace': Required[str],
    'id': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesCatalogItemTextResponseParams = TypedDict('EpicgamesCatalogItemTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'namespace': Required[str],
    'id': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesCatalogItemStreamParams = TypedDict('EpicgamesCatalogItemStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'namespace': Required[str],
    'id': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesCategoriesDefaultParams = TypedDict('EpicgamesCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesCategoriesTextResponseParams = TypedDict('EpicgamesCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesCategoriesStreamParams = TypedDict('EpicgamesCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesCategoryDefaultParams = TypedDict('EpicgamesCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesCategoryTextResponseParams = TypedDict('EpicgamesCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesCategoryStreamParams = TypedDict('EpicgamesCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesCountryDefaultParams = TypedDict('EpicgamesCountryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': Required[str],
    'currency': NotRequired[str],
}, total=False)

EpicgamesCountryTextResponseParams = TypedDict('EpicgamesCountryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': Required[str],
    'currency': NotRequired[str],
}, total=False)

EpicgamesCountryStreamParams = TypedDict('EpicgamesCountryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': Required[str],
    'currency': NotRequired[str],
}, total=False)

EpicgamesEventDefaultParams = TypedDict('EpicgamesEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesEventTextResponseParams = TypedDict('EpicgamesEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesEventStreamParams = TypedDict('EpicgamesEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesEventsDefaultParams = TypedDict('EpicgamesEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesEventsTextResponseParams = TypedDict('EpicgamesEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesEventsStreamParams = TypedDict('EpicgamesEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesExternalSearchDefaultParams = TypedDict('EpicgamesExternalSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)

EpicgamesExternalSearchTextResponseParams = TypedDict('EpicgamesExternalSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)

EpicgamesExternalSearchStreamParams = TypedDict('EpicgamesExternalSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)

EpicgamesFreePromotionsDefaultParams = TypedDict('EpicgamesFreePromotionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

EpicgamesFreePromotionsTextResponseParams = TypedDict('EpicgamesFreePromotionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

EpicgamesFreePromotionsStreamParams = TypedDict('EpicgamesFreePromotionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

EpicgamesNamespaceDefaultParams = TypedDict('EpicgamesNamespaceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'namespace': Required[str],
}, total=False)

EpicgamesNamespaceTextResponseParams = TypedDict('EpicgamesNamespaceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'namespace': Required[str],
}, total=False)

EpicgamesNamespaceStreamParams = TypedDict('EpicgamesNamespaceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'namespace': Required[str],
}, total=False)

EpicgamesNewsDefaultParams = TypedDict('EpicgamesNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
    'category': NotRequired[Literal['Launcher', 'News', 'fortnite']],
    'count': NotRequired[int],
    'start': NotRequired[int],
}, total=False)

EpicgamesNewsTextResponseParams = TypedDict('EpicgamesNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
    'category': NotRequired[Literal['Launcher', 'News', 'fortnite']],
    'count': NotRequired[int],
    'start': NotRequired[int],
}, total=False)

EpicgamesNewsStreamParams = TypedDict('EpicgamesNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
    'category': NotRequired[Literal['Launcher', 'News', 'fortnite']],
    'count': NotRequired[int],
    'start': NotRequired[int],
}, total=False)

EpicgamesOfferDefaultParams = TypedDict('EpicgamesOfferDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'namespace': Required[str],
    'id': Required[str],
    'country': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesOfferTextResponseParams = TypedDict('EpicgamesOfferTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'namespace': Required[str],
    'id': Required[str],
    'country': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesOfferStreamParams = TypedDict('EpicgamesOfferStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'namespace': Required[str],
    'id': Required[str],
    'country': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesProductConfigDefaultParams = TypedDict('EpicgamesProductConfigDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesProductConfigTextResponseParams = TypedDict('EpicgamesProductConfigTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesProductConfigStreamParams = TypedDict('EpicgamesProductConfigStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesProductDefaultParams = TypedDict('EpicgamesProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesProductTextResponseParams = TypedDict('EpicgamesProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesProductStreamParams = TypedDict('EpicgamesProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesRatingsDefaultParams = TypedDict('EpicgamesRatingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesRatingsTextResponseParams = TypedDict('EpicgamesRatingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesRatingsStreamParams = TypedDict('EpicgamesRatingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'namespace': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesSaleDefaultParams = TypedDict('EpicgamesSaleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesSaleTextResponseParams = TypedDict('EpicgamesSaleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesSaleStreamParams = TypedDict('EpicgamesSaleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesSalesDefaultParams = TypedDict('EpicgamesSalesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesSalesTextResponseParams = TypedDict('EpicgamesSalesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesSalesStreamParams = TypedDict('EpicgamesSalesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[Literal['ar', 'de', 'en-US', 'es-ES', 'es-MX', 'fr', 'it', 'ja', 'ko', 'pl', 'pt-BR', 'ru', 'th', 'tr', 'zh-CN', 'zh-Hant']],
}, total=False)

EpicgamesSearchDefaultParams = TypedDict('EpicgamesSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keywords': NotRequired[str],
    'category': NotRequired[str],
    'tag': NotRequired[str],
    'namespace': NotRequired[str],
    'sortBy': NotRequired[Literal['releaseDate', 'title', 'currentPrice', 'creationDate', 'effectiveDate', 'viewableDate', 'lastModifiedDate']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'onSale': NotRequired[bool],
    'freeGame': NotRequired[bool],
    'count': NotRequired[int],
    'start': NotRequired[int],
    'country': NotRequired[str],
    'allowCountries': NotRequired[str],
    'locale': NotRequired[str],
    'offerType': NotRequired[Literal['BASE_GAME', 'ADD_ON', 'DLC', 'EDITION', 'BUNDLE', 'DYNAMIC_BUNDLE', 'VIRTUAL_CURRENCY', 'OTHERS']],
    'comingSoon': NotRequired[bool],
    'priceRange': NotRequired[str],
    'itemNs': NotRequired[str],
    'releaseDate': NotRequired[str],
    'effectiveDate': NotRequired[str],
}, total=False)

EpicgamesSearchTextResponseParams = TypedDict('EpicgamesSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keywords': NotRequired[str],
    'category': NotRequired[str],
    'tag': NotRequired[str],
    'namespace': NotRequired[str],
    'sortBy': NotRequired[Literal['releaseDate', 'title', 'currentPrice', 'creationDate', 'effectiveDate', 'viewableDate', 'lastModifiedDate']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'onSale': NotRequired[bool],
    'freeGame': NotRequired[bool],
    'count': NotRequired[int],
    'start': NotRequired[int],
    'country': NotRequired[str],
    'allowCountries': NotRequired[str],
    'locale': NotRequired[str],
    'offerType': NotRequired[Literal['BASE_GAME', 'ADD_ON', 'DLC', 'EDITION', 'BUNDLE', 'DYNAMIC_BUNDLE', 'VIRTUAL_CURRENCY', 'OTHERS']],
    'comingSoon': NotRequired[bool],
    'priceRange': NotRequired[str],
    'itemNs': NotRequired[str],
    'releaseDate': NotRequired[str],
    'effectiveDate': NotRequired[str],
}, total=False)

EpicgamesSearchStreamParams = TypedDict('EpicgamesSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keywords': NotRequired[str],
    'category': NotRequired[str],
    'tag': NotRequired[str],
    'namespace': NotRequired[str],
    'sortBy': NotRequired[Literal['releaseDate', 'title', 'currentPrice', 'creationDate', 'effectiveDate', 'viewableDate', 'lastModifiedDate']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'onSale': NotRequired[bool],
    'freeGame': NotRequired[bool],
    'count': NotRequired[int],
    'start': NotRequired[int],
    'country': NotRequired[str],
    'allowCountries': NotRequired[str],
    'locale': NotRequired[str],
    'offerType': NotRequired[Literal['BASE_GAME', 'ADD_ON', 'DLC', 'EDITION', 'BUNDLE', 'DYNAMIC_BUNDLE', 'VIRTUAL_CURRENCY', 'OTHERS']],
    'comingSoon': NotRequired[bool],
    'priceRange': NotRequired[str],
    'itemNs': NotRequired[str],
    'releaseDate': NotRequired[str],
    'effectiveDate': NotRequired[str],
}, total=False)

EpicgamesSubItemsDefaultParams = TypedDict('EpicgamesSubItemsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'namespace': Required[str],
    'id': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesSubItemsTextResponseParams = TypedDict('EpicgamesSubItemsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'namespace': Required[str],
    'id': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesSubItemsStreamParams = TypedDict('EpicgamesSubItemsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'namespace': Required[str],
    'id': Required[str],
    'locale': NotRequired[str],
}, total=False)

EpicgamesTagsDefaultParams = TypedDict('EpicgamesTagsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group': NotRequired[str],
    'namespace': NotRequired[str],
    'locale': NotRequired[str],
    'sortBy': NotRequired[Literal['referenceCount', 'name']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)

EpicgamesTagsTextResponseParams = TypedDict('EpicgamesTagsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group': NotRequired[str],
    'namespace': NotRequired[str],
    'locale': NotRequired[str],
    'sortBy': NotRequired[Literal['referenceCount', 'name']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)

EpicgamesTagsStreamParams = TypedDict('EpicgamesTagsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group': NotRequired[str],
    'namespace': NotRequired[str],
    'locale': NotRequired[str],
    'sortBy': NotRequired[Literal['referenceCount', 'name']],
    'sortDir': NotRequired[Literal['ASC', 'DESC']],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)
