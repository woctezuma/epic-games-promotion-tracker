from src.promotion_utils import get_upcoming_promotional_offers, to_promo_element


class TestGetUpcomingPromotionalOffers:
    def test_returns_offers(self):
        store_element = {
            "promotions": {
                "upcomingPromotionalOffers": [
                    {
                        "promotionalOffers": [
                            {
                                "startDate": "2025-01-01T00:00:00.000Z",
                                "endDate": "2025-01-08T00:00:00.000Z",
                                "discountSetting": {"discountPercentage": 100},
                            }
                        ]
                    }
                ]
            }
        }
        offers = get_upcoming_promotional_offers(store_element)
        assert len(offers) == 1

    def test_missing_promotions_returns_empty(self):
        assert get_upcoming_promotional_offers({}) == []
        assert get_upcoming_promotional_offers({"promotions": None}) == []

    def test_empty_offers_returns_empty(self):
        store_element = {"promotions": {"upcomingPromotionalOffers": []}}
        assert get_upcoming_promotional_offers(store_element) == []


class TestToPromoElement:
    def test_free_game(self):
        offer = {
            "startDate": "2025-01-01T00:00:00.000Z",
            "endDate": "2025-01-08T00:00:00.000Z",
            "discountSetting": {"discountPercentage": 0},
        }
        promo = to_promo_element("my-game", "My Game", 1999, offer)
        assert promo["isFree"] is True
        assert promo["discountPercentage"] == 100
        assert promo["slug"] == "my-game"
        assert promo["title"] == "My Game"
        assert promo["originalPrice"] == 1999

    def test_discounted_game(self):
        offer = {
            "startDate": "2025-01-01T00:00:00.000Z",
            "endDate": "2025-01-08T00:00:00.000Z",
            "discountSetting": {"discountPercentage": 50},
        }
        promo = to_promo_element("my-game", "My Game", 1999, offer)
        assert promo["isFree"] is False
        assert promo["discountPercentage"] == 50

    def test_none_price(self):
        offer = {
            "startDate": "2025-01-01T00:00:00.000Z",
            "endDate": "2025-01-08T00:00:00.000Z",
            "discountSetting": {"discountPercentage": 75},
        }
        promo = to_promo_element("my-game", "My Game", None, offer)
        assert promo["originalPrice"] is None
        assert promo["discountPercentage"] == 25
