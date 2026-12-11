from src.slug_utils import is_dummy_product_slug, to_slug


class TestToSlug:
    def test_prefers_offer_slug(self):
        element = {
            "offerMappings": [{"pageSlug": "offer-slug"}],
            "productSlug": "product-slug",
            "urlSlug": "url-slug",
        }
        assert to_slug(element) == "offer-slug"

    def test_falls_back_to_product_slug(self):
        element = {
            "offerMappings": None,
            "productSlug": "product-slug",
            "urlSlug": "url-slug",
        }
        assert to_slug(element) == "product-slug"

    def test_falls_back_to_url_slug(self):
        element = {
            "offerMappings": None,
            "productSlug": "[]",
            "urlSlug": "url-slug",
        }
        assert to_slug(element) == "url-slug"

    def test_removes_home_suffix(self):
        element = {
            "offerMappings": None,
            "productSlug": "product-slug/home",
            "urlSlug": "url-slug",
        }
        assert to_slug(element) == "product-slug"


class TestIsDummyProductSlug:
    def test_dummy(self):
        assert is_dummy_product_slug("[]") is True

    def test_not_dummy(self):
        assert is_dummy_product_slug("real-slug") is False
