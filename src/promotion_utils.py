from typing import Any


def get_upcoming_promotional_offers(store_element: dict[str, Any]) -> list[dict[str, Any]]:
    try:
        promotion_list = store_element["promotions"]["upcomingPromotionalOffers"]
    except (TypeError, KeyError):
        promotion_list = []

    if len(promotion_list) > 0:
        promotional_offers = promotion_list[0]["promotionalOffers"]
    else:
        promotional_offers = []

    return promotional_offers


def to_promo_element(
    slug: str,
    title: str,
    price: int | None,
    promotional_offer: dict[str, Any],
) -> dict[str, Any]:
    ratio = promotional_offer["discountSetting"]["discountPercentage"]

    promo_element = {
        "slug": slug,
        "title": title,
        "originalPrice": price,
        "startDate": promotional_offer["startDate"],
        "endDate": promotional_offer["endDate"],
        "discountPercentage": 100 - ratio,
        "isFree": bool(ratio == 0),
    }

    return promo_element
