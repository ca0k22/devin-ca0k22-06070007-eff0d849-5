"""Tests for Product model and Inventory."""

import pytest

from src.models.product import Inventory, Product


class TestProduct:
    def test_creation_defaults(self):
        p = Product(name="Widget", price=9.99, sku="W001")
        assert p.quantity == 0
        assert p.category == "uncategorized"
        assert p.tags == []

    def test_is_in_stock(self):
        p = Product(name="Widget", price=9.99, sku="W001", quantity=5)
        assert p.is_in_stock()

    def test_not_in_stock(self):
        p = Product(name="Widget", price=9.99, sku="W001", quantity=0)
        assert not p.is_in_stock()

    def test_apply_discount(self):
        p = Product(name="Widget", price=100.0, sku="W001")
        assert p.apply_discount(25) == 75.0

    def test_apply_zero_discount(self):
        p = Product(name="Widget", price=100.0, sku="W001")
        assert p.apply_discount(0) == 100.0

    def test_apply_full_discount(self):
        p = Product(name="Widget", price=100.0, sku="W001")
        assert p.apply_discount(100) == 0.0

    def test_apply_invalid_discount(self):
        p = Product(name="Widget", price=100.0, sku="W001")
        with pytest.raises(ValueError):
            p.apply_discount(-10)
        with pytest.raises(ValueError):
            p.apply_discount(110)

    def test_add_stock(self):
        p = Product(name="Widget", price=9.99, sku="W001", quantity=5)
        p.add_stock(10)
        assert p.quantity == 15

    def test_add_stock_negative_raises(self):
        p = Product(name="Widget", price=9.99, sku="W001")
        with pytest.raises(ValueError):
            p.add_stock(-1)

    def test_remove_stock_success(self):
        p = Product(name="Widget", price=9.99, sku="W001", quantity=10)
        assert p.remove_stock(5)
        assert p.quantity == 5

    def test_remove_stock_insufficient(self):
        p = Product(name="Widget", price=9.99, sku="W001", quantity=3)
        assert not p.remove_stock(5)
        assert p.quantity == 3

    def test_remove_stock_negative_raises(self):
        p = Product(name="Widget", price=9.99, sku="W001", quantity=10)
        with pytest.raises(ValueError):
            p.remove_stock(-1)

    def test_add_tag(self):
        p = Product(name="Widget", price=9.99, sku="W001")
        p.add_tag("sale")
        assert p.has_tag("sale")

    def test_add_tag_idempotent(self):
        p = Product(name="Widget", price=9.99, sku="W001")
        p.add_tag("sale")
        p.add_tag("sale")
        assert p.tags.count("sale") == 1

    def test_has_tag_false(self):
        p = Product(name="Widget", price=9.99, sku="W001")
        assert not p.has_tag("nonexistent")


class TestInventory:
    def _sample_product(self, sku="W001", name="Widget", price=9.99, qty=10, category="electronics"):
        return Product(name=name, price=price, sku=sku, quantity=qty, category=category)

    def test_add_and_get(self):
        inv = Inventory()
        p = self._sample_product()
        inv.add_product(p)
        assert inv.get_product("W001") is p

    def test_add_duplicate_raises(self):
        inv = Inventory()
        inv.add_product(self._sample_product())
        with pytest.raises(ValueError, match="already exists"):
            inv.add_product(self._sample_product())

    def test_get_nonexistent(self):
        inv = Inventory()
        assert inv.get_product("NOPE") is None

    def test_remove_product(self):
        inv = Inventory()
        inv.add_product(self._sample_product())
        assert inv.remove_product("W001")
        assert inv.get_product("W001") is None

    def test_remove_nonexistent(self):
        inv = Inventory()
        assert not inv.remove_product("NOPE")

    def test_search_by_name(self):
        inv = Inventory()
        inv.add_product(self._sample_product(sku="W001", name="Blue Widget"))
        inv.add_product(self._sample_product(sku="G001", name="Green Gadget"))
        results = inv.search_by_name("widget")
        assert len(results) == 1
        assert results[0].sku == "W001"

    def test_get_by_category(self):
        inv = Inventory()
        inv.add_product(self._sample_product(sku="W001", category="electronics"))
        inv.add_product(self._sample_product(sku="B001", category="books"))
        electronics = inv.get_by_category("electronics")
        assert len(electronics) == 1

    def test_get_out_of_stock(self):
        inv = Inventory()
        inv.add_product(self._sample_product(sku="W001", qty=10))
        inv.add_product(self._sample_product(sku="W002", qty=0))
        oos = inv.get_out_of_stock()
        assert len(oos) == 1
        assert oos[0].sku == "W002"

    def test_total_value(self):
        inv = Inventory()
        inv.add_product(self._sample_product(sku="A", price=10.0, qty=5))
        inv.add_product(self._sample_product(sku="B", price=20.0, qty=3))
        assert inv.total_value() == 110.0

    def test_count(self):
        inv = Inventory()
        assert inv.count() == 0
        inv.add_product(self._sample_product(sku="W001"))
        assert inv.count() == 1
