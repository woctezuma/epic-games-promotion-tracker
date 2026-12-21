from src.price_utils import prepare_price_for_display, to_price, to_price_int, to_units


class TestToPrice:
    def test_valid_price(self):
        element = {"price": {"totalPrice": {"originalPrice": 1999}}}
        assert to_price(element) == 1999

    def test_none_price(self):
        assert to_price({"price": None}) is None



class TestPreparePriceForDisplay:
    def test_valid_price(self):
        assert prepare_price_for_display(1999) == "19,99€"

    def test_none_price(self):
        assert prepare_price_for_display(None) == "N/A"

    def test_negative_price(self):
        assert prepare_price_for_display(-1) == "N/A"

    def test_zero_price(self):
        assert prepare_price_for_display(0) == "0,00€"


class TestToUnits:
    def test_conversion(self):
        assert to_units(1999) == 19.99
        assert to_units(0) == 0.0


class TestToPriceInt:
    def test_valid_price_str(self):
        assert to_price_int("19,99€") == 1999

    def test_invalid_price_str(self):
        assert to_price_int("N/A") == -1
