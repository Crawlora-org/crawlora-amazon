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
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelAmazonSuggestResponseDoc = TypedDict('ModelAmazonSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[str]],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonSellerFeedbackResponseDoc = TypedDict('ModelAmazonSellerFeedbackResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAmazonSellerFeedback],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonSellerFeedback = TypedDict('ModelAmazonSellerFeedback', {
    'has_next_page': NotRequired[bool],
    'items': NotRequired[list[ModelAmazonSellerFeedbackItem]],
    'page': NotRequired[int],
    'period': NotRequired[str],
    'rating': NotRequired[str],
    'seller_id': NotRequired[str],
}, total=False)

ModelAmazonSellerFeedbackItem = TypedDict('ModelAmazonSellerFeedbackItem', {
    'content': NotRequired[str],
    'date': NotRequired[str],
    'is_suppressed': NotRequired[bool],
    'rating': NotRequired[int],
    'seller_reply': NotRequired[str],
    'seller_reply_date': NotRequired[str],
    'suppress_reason': NotRequired[str],
    'user_avatar': NotRequired[str],
    'user_link': NotRequired[str],
    'user_name': NotRequired[str],
}, total=False)

ModelAmazonSellerResponseDoc = TypedDict('ModelAmazonSellerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAmazonSeller],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonSeller = TypedDict('ModelAmazonSeller', {
    'about': NotRequired[str],
    'business_address': NotRequired[list[str]],
    'business_details': NotRequired[dict[str, str]],
    'business_name': NotRequired[str],
    'link': NotRequired[str],
    'logo': NotRequired[str],
    'name': NotRequired[str],
    'phone': NotRequired[str],
    'positive_percent': NotRequired[int],
    'rating': NotRequired[float],
    'ratings': NotRequired[ModelAmazonSellerRatings],
    'return_policy': NotRequired[str],
    'seller_id': NotRequired[str],
    'shipping_policy': NotRequired[str],
    'storefront_link': NotRequired[str],
}, total=False)

ModelAmazonSellerRatings = TypedDict('ModelAmazonSellerRatings', {
    '30d': NotRequired[ModelAmazonSellerRatingPeriod],
    '365d': NotRequired[ModelAmazonSellerRatingPeriod],
    '90d': NotRequired[ModelAmazonSellerRatingPeriod],
    'lifetime': NotRequired[ModelAmazonSellerRatingPeriod],
}, total=False)

ModelAmazonSellerRatingPeriod = TypedDict('ModelAmazonSellerRatingPeriod', {
    'count': NotRequired[int],
    'count_by_star': NotRequired[dict[str, int]],
    'count_with_text': NotRequired[int],
    'percent_by_star': NotRequired[dict[str, int]],
}, total=False)

ModelAmazonSearchFiltersResponseDoc = TypedDict('ModelAmazonSearchFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAmazonSearchFilters],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonSearchFilters = TypedDict('ModelAmazonSearchFilters', {
    'ads': NotRequired[list[ModelAmazonSearchAd]],
    'categories': NotRequired[list[ModelAmazonSearchCategory]],
    'currency': NotRequired[str],
    'filters': NotRequired[list[ModelAmazonSearchFilterGroup]],
    'price_range': NotRequired[ModelAmazonPriceRange],
    'product_rows': NotRequired[list[ModelAmazonSearchProductRow]],
    'sorts': NotRequired[list[ModelAmazonSearchSortOption]],
    'source_url': NotRequired[str],
    'total_results': NotRequired[int],
}, total=False)

ModelAmazonSearchSortOption = TypedDict('ModelAmazonSearchSortOption', {
    'is_selected': NotRequired[bool],
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelAmazonSearchProductRow = TypedDict('ModelAmazonSearchProductRow', {
    'after_result': NotRequired[int],
    'products': NotRequired[list[ModelAmazonSearchResponseItem]],
    'title': NotRequired[str],
}, total=False)

ModelAmazonSearchResponseItem = TypedDict('ModelAmazonSearchResponseItem', {
    'asin': NotRequired[str],
    'badges': NotRequired[list[str]],
    'coupon': NotRequired[str],
    'currency': NotRequired[str],
    'delivery': NotRequired[str],
    'image': NotRequired[str],
    'is_free_delivery': NotRequired[bool],
    'is_sponsored': NotRequired[bool],
    'link': NotRequired[str],
    'list_price': NotRequired[float],
    'more_choice': NotRequired[str],
    'number_of_bought_in_last_month': NotRequired[int],
    'price': NotRequired[float],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'title': NotRequired[str],
    'unit_price': NotRequired[str],
}, total=False)

ModelAmazonPriceRange = TypedDict('ModelAmazonPriceRange', {
    'max': NotRequired[float],
    'min': NotRequired[float],
}, total=False)

ModelAmazonSearchFilterGroup = TypedDict('ModelAmazonSearchFilterGroup', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'options': NotRequired[list[ModelAmazonSearchFilterOption]],
}, total=False)

ModelAmazonSearchFilterOption = TypedDict('ModelAmazonSearchFilterOption', {
    'is_selected': NotRequired[bool],
    'name': NotRequired[str],
    'refinement': NotRequired[str],
}, total=False)

ModelAmazonSearchCategory = TypedDict('ModelAmazonSearchCategory', {
    'is_current': NotRequired[bool],
    'level': NotRequired[int],
    'name': NotRequired[str],
    'node': NotRequired[str],
}, total=False)

ModelAmazonSearchAd = TypedDict('ModelAmazonSearchAd', {
    'brand': NotRequired[str],
    'headline': NotRequired[str],
    'image': NotRequired[str],
    'link': NotRequired[str],
    'logo': NotRequired[str],
    'position': NotRequired[Literal['top', 'results', 'bottom']],
    'products': NotRequired[list[ModelAmazonSearchAdProduct]],
    'type': NotRequired[Literal['brand', 'video']],
    'video': NotRequired[str],
}, total=False)

ModelAmazonSearchAdProduct = TypedDict('ModelAmazonSearchAdProduct', {
    'asin': NotRequired[str],
    'image': NotRequired[str],
    'link': NotRequired[str],
    'list_price': NotRequired[float],
    'price': NotRequired[float],
    'rating': NotRequired[float],
    'title': NotRequired[str],
}, total=False)

ModelAmazonSearchDepartmentsResponseDoc = TypedDict('ModelAmazonSearchDepartmentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[ModelAmazonSearchDepartment]],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonSearchDepartment = TypedDict('ModelAmazonSearchDepartment', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelAmazonSearchResponseDoc = TypedDict('ModelAmazonSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[ModelAmazonSearchResponseItem]],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonProductOffersResponseDoc = TypedDict('ModelAmazonProductOffersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAmazonOfferList],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonOfferList = TypedDict('ModelAmazonOfferList', {
    'asin': NotRequired[str],
    'currency': NotRequired[str],
    'featured_offer': NotRequired[ModelAmazonOffer],
    'has_next_page': NotRequired[bool],
    'offers': NotRequired[list[ModelAmazonOffer]],
    'page': NotRequired[int],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'title': NotRequired[str],
    'total_offers': NotRequired[int],
}, total=False)

ModelAmazonOffer = TypedDict('ModelAmazonOffer', {
    'condition': NotRequired[str],
    'condition_note': NotRequired[str],
    'delivery': NotRequired[list[ModelAmazonOfferDelivery]],
    'list_price': NotRequired[float],
    'price': NotRequired[float],
    'seller_id': NotRequired[str],
    'seller_name': NotRequired[str],
    'seller_positive_percent': NotRequired[int],
    'seller_rating': NotRequired[float],
    'seller_rating_count': NotRequired[int],
    'ships_from': NotRequired[str],
}, total=False)

ModelAmazonOfferDelivery = TypedDict('ModelAmazonOfferDelivery', {
    'price': NotRequired[float],
    'text': NotRequired[str],
    'time': NotRequired[str],
}, total=False)

ModelAmazonProductResponseDoc = TypedDict('ModelAmazonProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAmazonProduct],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonProduct = TypedDict('ModelAmazonProduct', {
    'about': NotRequired[str],
    'asin': NotRequired[str],
    'availability': NotRequired[bool],
    'availability_text': NotRequired[str],
    'badges': NotRequired[list[str]],
    'best_sellers_ranks': NotRequired[list[ModelAmazonBestSellersRank]],
    'brand_link': NotRequired[str],
    'brand_name': NotRequired[str],
    'categories': NotRequired[list[ModelAmazonProductCategory]],
    'contributors': NotRequired[list[ModelAmazonProductContributor]],
    'currency': NotRequired[str],
    'customers_say': NotRequired[str],
    'delivery': NotRequired[str],
    'description': NotRequired[str],
    'format': NotRequired[str],
    'images': NotRequired[list[str]],
    'is_free_delivery': NotRequired[bool],
    'is_free_return': NotRequired[bool],
    'link': NotRequired[str],
    'list_price': NotRequired[float],
    'low_confidence': NotRequired[bool],
    'marketplace': NotRequired[str],
    'number_of_bought_in_last_month': NotRequired[int],
    'other_offers_count': NotRequired[int],
    'other_offers_from_price': NotRequired[float],
    'overview': NotRequired[dict[str, str]],
    'parent_asin': NotRequired[str],
    'price': NotRequired[float],
    'product_details': NotRequired[dict[str, str]],
    'rating': NotRequired[float],
    'rating_hist': NotRequired[dict[str, float]],
    'review_count': NotRequired[int],
    'review_images': NotRequired[list[ModelAmazonReviewImage]],
    'review_insights': NotRequired[list[ModelAmazonReviewInsight]],
    'reviews': NotRequired[list[ModelAmazonReview]],
    'seller_id': NotRequired[str],
    'seller_link': NotRequired[str],
    'seller_name': NotRequired[str],
    'ships_from': NotRequired[str],
    'subscribe_price': NotRequired[float],
    'subscribe_price_lowest': NotRequired[float],
    'title': NotRequired[str],
    'variants': NotRequired[list[ModelAmazonProductVariant]],
}, total=False)

ModelAmazonProductVariant = TypedDict('ModelAmazonProductVariant', {
    'asin': NotRequired[str],
    'attributes': NotRequired[dict[str, str]],
}, total=False)

ModelAmazonReview = TypedDict('ModelAmazonReview', {
    'content': NotRequired[str],
    'country': NotRequired[str],
    'helpful_count': NotRequired[int],
    'link': NotRequired[str],
    'rating': NotRequired[float],
    'review_date': NotRequired[str],
    'title': NotRequired[str],
    'user_link': NotRequired[str],
    'user_name': NotRequired[str],
    'verified_purchase': NotRequired[bool],
}, total=False)

ModelAmazonReviewInsight = TypedDict('ModelAmazonReviewInsight', {
    'label': NotRequired[str],
    'mention_percent': NotRequired[int],
    'mentions': NotRequired[int],
    'sentiment': NotRequired[str],
    'summary': NotRequired[str],
}, total=False)

ModelAmazonReviewImage = TypedDict('ModelAmazonReviewImage', {
    'review_id': NotRequired[str],
    'thumbnail': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelAmazonProductContributor = TypedDict('ModelAmazonProductContributor', {
    'link': NotRequired[str],
    'name': NotRequired[str],
    'role': NotRequired[str],
}, total=False)

ModelAmazonProductCategory = TypedDict('ModelAmazonProductCategory', {
    'name': NotRequired[str],
    'node': NotRequired[str],
}, total=False)

ModelAmazonBestSellersRank = TypedDict('ModelAmazonBestSellersRank', {
    'category': NotRequired[str],
    'rank': NotRequired[int],
}, total=False)

ModelAmazonDealsResponseDoc = TypedDict('ModelAmazonDealsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAmazonDealsPage],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonDealsPage = TypedDict('ModelAmazonDealsPage', {
    'currency': NotRequired[str],
    'filters': NotRequired[ModelAmazonDealFilters],
    'has_next_page': NotRequired[bool],
    'items': NotRequired[list[ModelAmazonDeal]],
    'page': NotRequired[int],
}, total=False)

ModelAmazonDeal = TypedDict('ModelAmazonDeal', {
    'asin': NotRequired[str],
    'badge': NotRequired[str],
    'brand': NotRequired[str],
    'brand_id': NotRequired[str],
    'deal_state': NotRequired[str],
    'deal_type': NotRequired[str],
    'department_ids': NotRequired[list[str]],
    'discount_percent': NotRequired[int],
    'image': NotRequired[str],
    'link': NotRequired[str],
    'list_price': NotRequired[float],
    'list_price_label': NotRequired[str],
    'percent_claimed': NotRequired[float],
    'price': NotRequired[float],
    'product_type': NotRequired[str],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'title': NotRequired[str],
    'unit_price': NotRequired[str],
}, total=False)

ModelAmazonDealFilters = TypedDict('ModelAmazonDealFilters', {
    'brands': NotRequired[list[ModelAmazonDealFilterOption]],
    'departments': NotRequired[list[ModelAmazonDealFilterOption]],
    'discount_range': NotRequired[ModelAmazonPriceRange],
    'price_range': NotRequired[ModelAmazonPriceRange],
}, total=False)

ModelAmazonDealFilterOption = TypedDict('ModelAmazonDealFilterOption', {
    'id': NotRequired[str],
    'is_selected': NotRequired[bool],
    'name': NotRequired[str],
}, total=False)

ModelAmazonChartCategoriesResponseDoc = TypedDict('ModelAmazonChartCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAmazonChartCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonChartCategoriesResponse = TypedDict('ModelAmazonChartCategoriesResponse', {
    'categories': NotRequired[list[ModelAmazonChartCategory]],
    'category': NotRequired[ModelAmazonChartCategory],
    'chart': NotRequired[str],
    'department': NotRequired[str],
    'node': NotRequired[str],
}, total=False)

ModelAmazonChartCategory = TypedDict('ModelAmazonChartCategory', {
    'department': NotRequired[str],
    'link': NotRequired[str],
    'name': NotRequired[str],
    'node': NotRequired[str],
}, total=False)

ModelAmazonChartsResponseDoc = TypedDict('ModelAmazonChartsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAmazonChartResponse],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonChartResponse = TypedDict('ModelAmazonChartResponse', {
    'category_name': NotRequired[str],
    'chart': NotRequired[str],
    'currency': NotRequired[str],
    'department': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'items': NotRequired[list[ModelAmazonChartItem]],
    'node': NotRequired[str],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelAmazonChartItem = TypedDict('ModelAmazonChartItem', {
    'asin': NotRequired[str],
    'image': NotRequired[str],
    'link': NotRequired[str],
    'price': NotRequired[float],
    'rank': NotRequired[int],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'title': NotRequired[str],
}, total=False)

AmazonChartsResponse = ModelAmazonChartsResponseDoc
AmazonChartsParams = TypedDict('AmazonChartsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chart': Required[Literal['best_sellers', 'new_releases', 'most_wished_for']],
    'department': Required[str],
    'node': NotRequired[str],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonChartsCategoriesResponse = ModelAmazonChartCategoriesResponseDoc
AmazonChartsCategoriesParams = TypedDict('AmazonChartsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chart': Required[Literal['best_sellers', 'new_releases', 'most_wished_for']],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonDealsResponse = ModelAmazonDealsResponseDoc
AmazonDealsParams = TypedDict('AmazonDealsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'department': NotRequired[str],
    'brands': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_discount': NotRequired[int],
    'max_discount': NotRequired[int],
    'min_rating': NotRequired[Literal[4]],
    'prime': NotRequired[Literal['exclusive', 'early_access']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonProductResponse = ModelAmazonProductResponseDoc
AmazonProductParams = TypedDict('AmazonProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'asin': Required[str],
    'language': NotRequired[Literal['en_US', 'en_CA', 'es_MX', 'pt_BR', 'en_GB', 'en_IE', 'pl_PL', 'tr_TR', 'en_AE', 'en_IN', 'en_SG', 'en_AU', 'en_ZA']],
    'currency': NotRequired[Literal['USD', 'CAD', 'MXN', 'BRL', 'GBP', 'EUR', 'SEK', 'PLN', 'TRY', 'AED', 'SAR', 'EGP', 'INR', 'JPY', 'SGD', 'AUD', 'ZAR']],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonProductOffersResponse = ModelAmazonProductOffersResponseDoc
AmazonProductOffersParams = TypedDict('AmazonProductOffersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'asin': Required[str],
    'condition': NotRequired[Literal['new', 'used', 'used_like_new', 'used_very_good', 'used_good', 'used_acceptable', 'collectible']],
    'prime': NotRequired[bool],
    'free_shipping': NotRequired[bool],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchResponse = ModelAmazonSearchResponseDoc
AmazonSearchParams = TypedDict('AmazonSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'k': NotRequired[str],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'refinements': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'seller_id': NotRequired[str],
    's': NotRequired[Literal['relevanceblender', 'relevancerank', 'featured-rank', 'price-asc-rank', 'price-desc-rank', 'review-rank', 'date-desc-rank', 'exact-aware-popularity-rank']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchDepartmentsResponse = ModelAmazonSearchDepartmentsResponseDoc
AmazonSearchDepartmentsParams = TypedDict('AmazonSearchDepartmentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchFiltersResponse = ModelAmazonSearchFiltersResponseDoc
AmazonSearchFiltersParams = TypedDict('AmazonSearchFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'k': NotRequired[str],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'refinements': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'seller_id': NotRequired[str],
    's': NotRequired[Literal['relevanceblender', 'relevancerank', 'featured-rank', 'price-asc-rank', 'price-desc-rank', 'review-rank', 'date-desc-rank', 'exact-aware-popularity-rank']],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSellerResponse = ModelAmazonSellerResponseDoc
AmazonSellerParams = TypedDict('AmazonSellerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'seller_id': Required[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSellerFeedbackResponse = ModelAmazonSellerFeedbackResponseDoc
AmazonSellerFeedbackParams = TypedDict('AmazonSellerFeedbackParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'seller_id': Required[str],
    'rating': NotRequired[Literal['all', '5', '4', '3', '2', '1', 'positive', 'critical']],
    'period': NotRequired[Literal['lifetime', '365d', '90d', '30d']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSuggestResponse = ModelAmazonSuggestResponseDoc
AmazonSuggestParams = TypedDict('AmazonSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': Required[str],
    'department': NotRequired[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

class AmazonGroup:
    @overload
    def charts(self, **params: Unpack[AmazonChartsStreamParams]) -> BinaryIO: ...
    @overload
    def charts(self, **params: Unpack[AmazonChartsTextResponseParams]) -> str: ...
    @overload
    def charts(self, **params: Unpack[AmazonChartsDefaultParams]) -> AmazonChartsResponse: ...
    @overload
    def charts_categories(self, **params: Unpack[AmazonChartsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def charts_categories(self, **params: Unpack[AmazonChartsCategoriesTextResponseParams]) -> str: ...
    @overload
    def charts_categories(self, **params: Unpack[AmazonChartsCategoriesDefaultParams]) -> AmazonChartsCategoriesResponse: ...
    @overload
    def deals(self, **params: Unpack[AmazonDealsStreamParams]) -> BinaryIO: ...
    @overload
    def deals(self, **params: Unpack[AmazonDealsTextResponseParams]) -> str: ...
    @overload
    def deals(self, **params: Unpack[AmazonDealsDefaultParams]) -> AmazonDealsResponse: ...
    @overload
    def product(self, **params: Unpack[AmazonProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[AmazonProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[AmazonProductDefaultParams]) -> AmazonProductResponse: ...
    @overload
    def product_offers(self, **params: Unpack[AmazonProductOffersStreamParams]) -> BinaryIO: ...
    @overload
    def product_offers(self, **params: Unpack[AmazonProductOffersTextResponseParams]) -> str: ...
    @overload
    def product_offers(self, **params: Unpack[AmazonProductOffersDefaultParams]) -> AmazonProductOffersResponse: ...
    @overload
    def search(self, **params: Unpack[AmazonSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[AmazonSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[AmazonSearchDefaultParams]) -> AmazonSearchResponse: ...
    @overload
    def search_departments(self, **params: Unpack[AmazonSearchDepartmentsStreamParams]) -> BinaryIO: ...
    @overload
    def search_departments(self, **params: Unpack[AmazonSearchDepartmentsTextResponseParams]) -> str: ...
    @overload
    def search_departments(self, **params: Unpack[AmazonSearchDepartmentsDefaultParams]) -> AmazonSearchDepartmentsResponse: ...
    @overload
    def search_filters(self, **params: Unpack[AmazonSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def search_filters(self, **params: Unpack[AmazonSearchFiltersTextResponseParams]) -> str: ...
    @overload
    def search_filters(self, **params: Unpack[AmazonSearchFiltersDefaultParams]) -> AmazonSearchFiltersResponse: ...
    @overload
    def seller(self, **params: Unpack[AmazonSellerStreamParams]) -> BinaryIO: ...
    @overload
    def seller(self, **params: Unpack[AmazonSellerTextResponseParams]) -> str: ...
    @overload
    def seller(self, **params: Unpack[AmazonSellerDefaultParams]) -> AmazonSellerResponse: ...
    @overload
    def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackStreamParams]) -> BinaryIO: ...
    @overload
    def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackTextResponseParams]) -> str: ...
    @overload
    def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackDefaultParams]) -> AmazonSellerFeedbackResponse: ...
    @overload
    def suggest(self, **params: Unpack[AmazonSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[AmazonSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[AmazonSuggestDefaultParams]) -> AmazonSuggestResponse: ...

OperationId = Literal[
    'amazon-charts',
    'amazon-charts-categories',
    'amazon-deals',
    'amazon-product',
    'amazon-product-offers',
    'amazon-search',
    'amazon-search-departments',
    'amazon-search-filters',
    'amazon-seller',
    'amazon-seller-feedback',
    'amazon-suggest',
]

class CrawloraClient:
    amazon: AmazonGroup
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
        operation_id: Literal['amazon-charts'],
        params: AmazonChartsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonChartsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-charts-categories'],
        params: AmazonChartsCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonChartsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-deals'],
        params: AmazonDealsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonDealsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-product'],
        params: AmazonProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-product-offers'],
        params: AmazonProductOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonProductOffersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-search'],
        params: AmazonSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-search-departments'],
        params: AmazonSearchDepartmentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSearchDepartmentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-search-filters'],
        params: AmazonSearchFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSearchFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-seller'],
        params: AmazonSellerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSellerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-seller-feedback'],
        params: AmazonSellerFeedbackParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSellerFeedbackResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-suggest'],
        params: AmazonSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSuggestResponse: ...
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
        operation_id: Literal['amazon-charts'],
        params: AmazonChartsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonChartsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-charts-categories'],
        params: AmazonChartsCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonChartsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-deals'],
        params: AmazonDealsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonDealsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-product'],
        params: AmazonProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-product-offers'],
        params: AmazonProductOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonProductOffersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-search'],
        params: AmazonSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-search-departments'],
        params: AmazonSearchDepartmentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSearchDepartmentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-search-filters'],
        params: AmazonSearchFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSearchFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-seller'],
        params: AmazonSellerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSellerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-seller-feedback'],
        params: AmazonSellerFeedbackParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSellerFeedbackResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-suggest'],
        params: AmazonSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AmazonSuggestResponse: ...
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

class AmazonClient(CrawloraClient):
    def __enter__(self) -> AmazonClient: ...
    @overload
    def charts(self, **params: Unpack[AmazonChartsStreamParams]) -> BinaryIO: ...
    @overload
    def charts(self, **params: Unpack[AmazonChartsTextResponseParams]) -> str: ...
    @overload
    def charts(self, **params: Unpack[AmazonChartsDefaultParams]) -> AmazonChartsResponse: ...
    @overload
    def charts_categories(self, **params: Unpack[AmazonChartsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def charts_categories(self, **params: Unpack[AmazonChartsCategoriesTextResponseParams]) -> str: ...
    @overload
    def charts_categories(self, **params: Unpack[AmazonChartsCategoriesDefaultParams]) -> AmazonChartsCategoriesResponse: ...
    @overload
    def deals(self, **params: Unpack[AmazonDealsStreamParams]) -> BinaryIO: ...
    @overload
    def deals(self, **params: Unpack[AmazonDealsTextResponseParams]) -> str: ...
    @overload
    def deals(self, **params: Unpack[AmazonDealsDefaultParams]) -> AmazonDealsResponse: ...
    @overload
    def product(self, **params: Unpack[AmazonProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[AmazonProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[AmazonProductDefaultParams]) -> AmazonProductResponse: ...
    @overload
    def product_offers(self, **params: Unpack[AmazonProductOffersStreamParams]) -> BinaryIO: ...
    @overload
    def product_offers(self, **params: Unpack[AmazonProductOffersTextResponseParams]) -> str: ...
    @overload
    def product_offers(self, **params: Unpack[AmazonProductOffersDefaultParams]) -> AmazonProductOffersResponse: ...
    @overload
    def search(self, **params: Unpack[AmazonSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[AmazonSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[AmazonSearchDefaultParams]) -> AmazonSearchResponse: ...
    @overload
    def search_departments(self, **params: Unpack[AmazonSearchDepartmentsStreamParams]) -> BinaryIO: ...
    @overload
    def search_departments(self, **params: Unpack[AmazonSearchDepartmentsTextResponseParams]) -> str: ...
    @overload
    def search_departments(self, **params: Unpack[AmazonSearchDepartmentsDefaultParams]) -> AmazonSearchDepartmentsResponse: ...
    @overload
    def search_filters(self, **params: Unpack[AmazonSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def search_filters(self, **params: Unpack[AmazonSearchFiltersTextResponseParams]) -> str: ...
    @overload
    def search_filters(self, **params: Unpack[AmazonSearchFiltersDefaultParams]) -> AmazonSearchFiltersResponse: ...
    @overload
    def seller(self, **params: Unpack[AmazonSellerStreamParams]) -> BinaryIO: ...
    @overload
    def seller(self, **params: Unpack[AmazonSellerTextResponseParams]) -> str: ...
    @overload
    def seller(self, **params: Unpack[AmazonSellerDefaultParams]) -> AmazonSellerResponse: ...
    @overload
    def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackStreamParams]) -> BinaryIO: ...
    @overload
    def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackTextResponseParams]) -> str: ...
    @overload
    def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackDefaultParams]) -> AmazonSellerFeedbackResponse: ...
    @overload
    def suggest(self, **params: Unpack[AmazonSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[AmazonSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[AmazonSuggestDefaultParams]) -> AmazonSuggestResponse: ...

class AsyncAmazonClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncAmazonClient: ...
    amazon: _AsyncAmazonGroup
    @overload
    async def charts(self, **params: Unpack[AmazonChartsStreamParams]) -> BinaryIO: ...
    @overload
    async def charts(self, **params: Unpack[AmazonChartsTextResponseParams]) -> str: ...
    @overload
    async def charts(self, **params: Unpack[AmazonChartsDefaultParams]) -> AmazonChartsResponse: ...
    @overload
    async def charts_categories(self, **params: Unpack[AmazonChartsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def charts_categories(self, **params: Unpack[AmazonChartsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def charts_categories(self, **params: Unpack[AmazonChartsCategoriesDefaultParams]) -> AmazonChartsCategoriesResponse: ...
    @overload
    async def deals(self, **params: Unpack[AmazonDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def deals(self, **params: Unpack[AmazonDealsTextResponseParams]) -> str: ...
    @overload
    async def deals(self, **params: Unpack[AmazonDealsDefaultParams]) -> AmazonDealsResponse: ...
    @overload
    async def product(self, **params: Unpack[AmazonProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[AmazonProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[AmazonProductDefaultParams]) -> AmazonProductResponse: ...
    @overload
    async def product_offers(self, **params: Unpack[AmazonProductOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def product_offers(self, **params: Unpack[AmazonProductOffersTextResponseParams]) -> str: ...
    @overload
    async def product_offers(self, **params: Unpack[AmazonProductOffersDefaultParams]) -> AmazonProductOffersResponse: ...
    @overload
    async def search(self, **params: Unpack[AmazonSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[AmazonSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[AmazonSearchDefaultParams]) -> AmazonSearchResponse: ...
    @overload
    async def search_departments(self, **params: Unpack[AmazonSearchDepartmentsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_departments(self, **params: Unpack[AmazonSearchDepartmentsTextResponseParams]) -> str: ...
    @overload
    async def search_departments(self, **params: Unpack[AmazonSearchDepartmentsDefaultParams]) -> AmazonSearchDepartmentsResponse: ...
    @overload
    async def search_filters(self, **params: Unpack[AmazonSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def search_filters(self, **params: Unpack[AmazonSearchFiltersTextResponseParams]) -> str: ...
    @overload
    async def search_filters(self, **params: Unpack[AmazonSearchFiltersDefaultParams]) -> AmazonSearchFiltersResponse: ...
    @overload
    async def seller(self, **params: Unpack[AmazonSellerStreamParams]) -> BinaryIO: ...
    @overload
    async def seller(self, **params: Unpack[AmazonSellerTextResponseParams]) -> str: ...
    @overload
    async def seller(self, **params: Unpack[AmazonSellerDefaultParams]) -> AmazonSellerResponse: ...
    @overload
    async def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackStreamParams]) -> BinaryIO: ...
    @overload
    async def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackTextResponseParams]) -> str: ...
    @overload
    async def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackDefaultParams]) -> AmazonSellerFeedbackResponse: ...
    @overload
    async def suggest(self, **params: Unpack[AmazonSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[AmazonSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[AmazonSuggestDefaultParams]) -> AmazonSuggestResponse: ...

class _AsyncAmazonGroup:
    @overload
    async def charts(self, **params: Unpack[AmazonChartsStreamParams]) -> BinaryIO: ...
    @overload
    async def charts(self, **params: Unpack[AmazonChartsTextResponseParams]) -> str: ...
    @overload
    async def charts(self, **params: Unpack[AmazonChartsDefaultParams]) -> AmazonChartsResponse: ...
    @overload
    async def charts_categories(self, **params: Unpack[AmazonChartsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def charts_categories(self, **params: Unpack[AmazonChartsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def charts_categories(self, **params: Unpack[AmazonChartsCategoriesDefaultParams]) -> AmazonChartsCategoriesResponse: ...
    @overload
    async def deals(self, **params: Unpack[AmazonDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def deals(self, **params: Unpack[AmazonDealsTextResponseParams]) -> str: ...
    @overload
    async def deals(self, **params: Unpack[AmazonDealsDefaultParams]) -> AmazonDealsResponse: ...
    @overload
    async def product(self, **params: Unpack[AmazonProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[AmazonProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[AmazonProductDefaultParams]) -> AmazonProductResponse: ...
    @overload
    async def product_offers(self, **params: Unpack[AmazonProductOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def product_offers(self, **params: Unpack[AmazonProductOffersTextResponseParams]) -> str: ...
    @overload
    async def product_offers(self, **params: Unpack[AmazonProductOffersDefaultParams]) -> AmazonProductOffersResponse: ...
    @overload
    async def search(self, **params: Unpack[AmazonSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[AmazonSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[AmazonSearchDefaultParams]) -> AmazonSearchResponse: ...
    @overload
    async def search_departments(self, **params: Unpack[AmazonSearchDepartmentsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_departments(self, **params: Unpack[AmazonSearchDepartmentsTextResponseParams]) -> str: ...
    @overload
    async def search_departments(self, **params: Unpack[AmazonSearchDepartmentsDefaultParams]) -> AmazonSearchDepartmentsResponse: ...
    @overload
    async def search_filters(self, **params: Unpack[AmazonSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def search_filters(self, **params: Unpack[AmazonSearchFiltersTextResponseParams]) -> str: ...
    @overload
    async def search_filters(self, **params: Unpack[AmazonSearchFiltersDefaultParams]) -> AmazonSearchFiltersResponse: ...
    @overload
    async def seller(self, **params: Unpack[AmazonSellerStreamParams]) -> BinaryIO: ...
    @overload
    async def seller(self, **params: Unpack[AmazonSellerTextResponseParams]) -> str: ...
    @overload
    async def seller(self, **params: Unpack[AmazonSellerDefaultParams]) -> AmazonSellerResponse: ...
    @overload
    async def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackStreamParams]) -> BinaryIO: ...
    @overload
    async def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackTextResponseParams]) -> str: ...
    @overload
    async def seller_feedback(self, **params: Unpack[AmazonSellerFeedbackDefaultParams]) -> AmazonSellerFeedbackResponse: ...
    @overload
    async def suggest(self, **params: Unpack[AmazonSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[AmazonSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[AmazonSuggestDefaultParams]) -> AmazonSuggestResponse: ...

AmazonChartsDefaultParams = TypedDict('AmazonChartsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chart': Required[Literal['best_sellers', 'new_releases', 'most_wished_for']],
    'department': Required[str],
    'node': NotRequired[str],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonChartsTextResponseParams = TypedDict('AmazonChartsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chart': Required[Literal['best_sellers', 'new_releases', 'most_wished_for']],
    'department': Required[str],
    'node': NotRequired[str],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonChartsStreamParams = TypedDict('AmazonChartsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chart': Required[Literal['best_sellers', 'new_releases', 'most_wished_for']],
    'department': Required[str],
    'node': NotRequired[str],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonChartsCategoriesDefaultParams = TypedDict('AmazonChartsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chart': Required[Literal['best_sellers', 'new_releases', 'most_wished_for']],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonChartsCategoriesTextResponseParams = TypedDict('AmazonChartsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chart': Required[Literal['best_sellers', 'new_releases', 'most_wished_for']],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonChartsCategoriesStreamParams = TypedDict('AmazonChartsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chart': Required[Literal['best_sellers', 'new_releases', 'most_wished_for']],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonDealsDefaultParams = TypedDict('AmazonDealsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'department': NotRequired[str],
    'brands': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_discount': NotRequired[int],
    'max_discount': NotRequired[int],
    'min_rating': NotRequired[Literal[4]],
    'prime': NotRequired[Literal['exclusive', 'early_access']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonDealsTextResponseParams = TypedDict('AmazonDealsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'department': NotRequired[str],
    'brands': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_discount': NotRequired[int],
    'max_discount': NotRequired[int],
    'min_rating': NotRequired[Literal[4]],
    'prime': NotRequired[Literal['exclusive', 'early_access']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonDealsStreamParams = TypedDict('AmazonDealsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'department': NotRequired[str],
    'brands': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_discount': NotRequired[int],
    'max_discount': NotRequired[int],
    'min_rating': NotRequired[Literal[4]],
    'prime': NotRequired[Literal['exclusive', 'early_access']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonProductDefaultParams = TypedDict('AmazonProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'asin': Required[str],
    'language': NotRequired[Literal['en_US', 'en_CA', 'es_MX', 'pt_BR', 'en_GB', 'en_IE', 'pl_PL', 'tr_TR', 'en_AE', 'en_IN', 'en_SG', 'en_AU', 'en_ZA']],
    'currency': NotRequired[Literal['USD', 'CAD', 'MXN', 'BRL', 'GBP', 'EUR', 'SEK', 'PLN', 'TRY', 'AED', 'SAR', 'EGP', 'INR', 'JPY', 'SGD', 'AUD', 'ZAR']],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonProductTextResponseParams = TypedDict('AmazonProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'asin': Required[str],
    'language': NotRequired[Literal['en_US', 'en_CA', 'es_MX', 'pt_BR', 'en_GB', 'en_IE', 'pl_PL', 'tr_TR', 'en_AE', 'en_IN', 'en_SG', 'en_AU', 'en_ZA']],
    'currency': NotRequired[Literal['USD', 'CAD', 'MXN', 'BRL', 'GBP', 'EUR', 'SEK', 'PLN', 'TRY', 'AED', 'SAR', 'EGP', 'INR', 'JPY', 'SGD', 'AUD', 'ZAR']],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonProductStreamParams = TypedDict('AmazonProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'asin': Required[str],
    'language': NotRequired[Literal['en_US', 'en_CA', 'es_MX', 'pt_BR', 'en_GB', 'en_IE', 'pl_PL', 'tr_TR', 'en_AE', 'en_IN', 'en_SG', 'en_AU', 'en_ZA']],
    'currency': NotRequired[Literal['USD', 'CAD', 'MXN', 'BRL', 'GBP', 'EUR', 'SEK', 'PLN', 'TRY', 'AED', 'SAR', 'EGP', 'INR', 'JPY', 'SGD', 'AUD', 'ZAR']],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonProductOffersDefaultParams = TypedDict('AmazonProductOffersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'asin': Required[str],
    'condition': NotRequired[Literal['new', 'used', 'used_like_new', 'used_very_good', 'used_good', 'used_acceptable', 'collectible']],
    'prime': NotRequired[bool],
    'free_shipping': NotRequired[bool],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonProductOffersTextResponseParams = TypedDict('AmazonProductOffersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'asin': Required[str],
    'condition': NotRequired[Literal['new', 'used', 'used_like_new', 'used_very_good', 'used_good', 'used_acceptable', 'collectible']],
    'prime': NotRequired[bool],
    'free_shipping': NotRequired[bool],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonProductOffersStreamParams = TypedDict('AmazonProductOffersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'asin': Required[str],
    'condition': NotRequired[Literal['new', 'used', 'used_like_new', 'used_very_good', 'used_good', 'used_acceptable', 'collectible']],
    'prime': NotRequired[bool],
    'free_shipping': NotRequired[bool],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchDefaultParams = TypedDict('AmazonSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'k': NotRequired[str],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'refinements': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'seller_id': NotRequired[str],
    's': NotRequired[Literal['relevanceblender', 'relevancerank', 'featured-rank', 'price-asc-rank', 'price-desc-rank', 'review-rank', 'date-desc-rank', 'exact-aware-popularity-rank']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchTextResponseParams = TypedDict('AmazonSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'k': NotRequired[str],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'refinements': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'seller_id': NotRequired[str],
    's': NotRequired[Literal['relevanceblender', 'relevancerank', 'featured-rank', 'price-asc-rank', 'price-desc-rank', 'review-rank', 'date-desc-rank', 'exact-aware-popularity-rank']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchStreamParams = TypedDict('AmazonSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'k': NotRequired[str],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'refinements': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'seller_id': NotRequired[str],
    's': NotRequired[Literal['relevanceblender', 'relevancerank', 'featured-rank', 'price-asc-rank', 'price-desc-rank', 'review-rank', 'date-desc-rank', 'exact-aware-popularity-rank']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchDepartmentsDefaultParams = TypedDict('AmazonSearchDepartmentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchDepartmentsTextResponseParams = TypedDict('AmazonSearchDepartmentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchDepartmentsStreamParams = TypedDict('AmazonSearchDepartmentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchFiltersDefaultParams = TypedDict('AmazonSearchFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'k': NotRequired[str],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'refinements': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'seller_id': NotRequired[str],
    's': NotRequired[Literal['relevanceblender', 'relevancerank', 'featured-rank', 'price-asc-rank', 'price-desc-rank', 'review-rank', 'date-desc-rank', 'exact-aware-popularity-rank']],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchFiltersTextResponseParams = TypedDict('AmazonSearchFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'k': NotRequired[str],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'refinements': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'seller_id': NotRequired[str],
    's': NotRequired[Literal['relevanceblender', 'relevancerank', 'featured-rank', 'price-asc-rank', 'price-desc-rank', 'review-rank', 'date-desc-rank', 'exact-aware-popularity-rank']],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSearchFiltersStreamParams = TypedDict('AmazonSearchFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'k': NotRequired[str],
    'department': NotRequired[str],
    'node': NotRequired[str],
    'refinements': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'seller_id': NotRequired[str],
    's': NotRequired[Literal['relevanceblender', 'relevancerank', 'featured-rank', 'price-asc-rank', 'price-desc-rank', 'review-rank', 'date-desc-rank', 'exact-aware-popularity-rank']],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSellerDefaultParams = TypedDict('AmazonSellerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'seller_id': Required[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSellerTextResponseParams = TypedDict('AmazonSellerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'seller_id': Required[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSellerStreamParams = TypedDict('AmazonSellerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'seller_id': Required[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSellerFeedbackDefaultParams = TypedDict('AmazonSellerFeedbackDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'seller_id': Required[str],
    'rating': NotRequired[Literal['all', '5', '4', '3', '2', '1', 'positive', 'critical']],
    'period': NotRequired[Literal['lifetime', '365d', '90d', '30d']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSellerFeedbackTextResponseParams = TypedDict('AmazonSellerFeedbackTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'seller_id': Required[str],
    'rating': NotRequired[Literal['all', '5', '4', '3', '2', '1', 'positive', 'critical']],
    'period': NotRequired[Literal['lifetime', '365d', '90d', '30d']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSellerFeedbackStreamParams = TypedDict('AmazonSellerFeedbackStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'seller_id': Required[str],
    'rating': NotRequired[Literal['all', '5', '4', '3', '2', '1', 'positive', 'critical']],
    'period': NotRequired[Literal['lifetime', '365d', '90d', '30d']],
    'page': NotRequired[int],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSuggestDefaultParams = TypedDict('AmazonSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': Required[str],
    'department': NotRequired[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSuggestTextResponseParams = TypedDict('AmazonSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': Required[str],
    'department': NotRequired[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)

AmazonSuggestStreamParams = TypedDict('AmazonSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': Required[str],
    'department': NotRequired[str],
    'marketplace': NotRequired[Literal['us', 'ca', 'mx', 'br', 'uk', 'ie', 'de', 'fr', 'it', 'es', 'nl', 'be', 'se', 'pl', 'tr', 'ae', 'sa', 'eg', 'in', 'jp', 'sg', 'au', 'za']],
}, total=False)
