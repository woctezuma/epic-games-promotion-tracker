from src.parse_store_element import (
    extract_upcoming_promos_from_several_elements,
    extract_upcoming_promos_from_single_element,
)


def _make_store_element(offers):
    return {
        "title": "Test Game",
        "offerMappings": [{"pageSlug": "test-game"}],
        "productSlug": "test-game",
        "urlSlug": "test-game",
        "price": {"totalPrice": {"originalPrice": 2999}},
        "promotions": {"upcomingPromotionalOffers": [{"promotionalOffers": offers}]},
    }


class TestExtractUpcomingPromosFromSingleElement:
    def test_with_offers(self):
        offers = [
            {
                "startDate": "2025-01-01T00:00:00.000Z",
                "endDate": "2025-01-08T00:00:00.000Z",
                "discountSetting": {"discountPercentage": 0},
            }
        ]
        element = _make_store_element(offers)
        promos = extract_upcoming_promos_from_single_element(element)
        assert len(promos) == 1
        assert promos[0]["isFree"] is True
        assert promos[0]["title"] == "Test Game"

    def test_without_offers(self):
        element = _make_store_element([])
        promos = extract_upcoming_promos_from_single_element(element)
        assert promos == []


class TestExtractUpcomingPromosFromSeveralElements:
    def test_multiple_elements(self):
        offer = {
            "startDate": "2025-01-01T00:00:00.000Z",
            "endDate": "2025-01-08T00:00:00.000Z",
            "discountSetting": {"discountPercentage": 50},
        }
        elements = [_make_store_element([offer]), _make_store_element([offer])]
        promos = extract_upcoming_promos_from_several_elements(elements)
        assert len(promos) == 2

    def test_empty_list(self):
        assert extract_upcoming_promos_from_several_elements([]) == []
