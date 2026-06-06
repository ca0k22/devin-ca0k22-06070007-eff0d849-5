"""Product model and inventory management."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Product:
    """Represents a product."""

    name: str
    price: float
    sku: str
    quantity: int = 0
    category: str = "uncategorized"
    tags: List[str] = field(default_factory=list)

    def is_in_stock(self) -> bool:
        """Check if product is in stock."""
        return self.quantity > 0

    def apply_discount(self, percent: float) -> float:
        """Apply a percentage discount and return the new price."""
        if percent < 0 or percent > 100:
            raise ValueError("Discount must be between 0 and 100")
        return round(self.price * (1 - percent / 100), 2)

    def add_stock(self, amount: int) -> None:
        """Add stock quantity."""
        if amount < 0:
            raise ValueError("Cannot add negative stock")
        self.quantity += amount

    def remove_stock(self, amount: int) -> bool:
        """Remove stock quantity. Returns True if successful."""
        if amount < 0:
            raise ValueError("Cannot remove negative stock")
        if amount > self.quantity:
            return False
        self.quantity -= amount
        return True

    def add_tag(self, tag: str) -> None:
        """Add a tag to the product."""
        if tag not in self.tags:
            self.tags.append(tag)

    def has_tag(self, tag: str) -> bool:
        """Check if product has a specific tag."""
        return tag in self.tags


class Inventory:
    """Manages a collection of products."""

    def __init__(self) -> None:
        self._products: Dict[str, Product] = {}

    def add_product(self, product: Product) -> None:
        """Add a product to inventory."""
        if product.sku in self._products:
            raise ValueError(f"Product with SKU '{product.sku}' already exists")
        self._products[product.sku] = product

    def get_product(self, sku: str) -> Optional[Product]:
        """Get a product by SKU."""
        return self._products.get(sku)

    def remove_product(self, sku: str) -> bool:
        """Remove a product from inventory."""
        if sku in self._products:
            del self._products[sku]
            return True
        return False

    def search_by_name(self, query: str) -> List[Product]:
        """Search products by name (case-insensitive)."""
        query_lower = query.lower()
        return [p for p in self._products.values() if query_lower in p.name.lower()]

    def get_by_category(self, category: str) -> List[Product]:
        """Get all products in a category."""
        return [p for p in self._products.values() if p.category == category]

    def get_out_of_stock(self) -> List[Product]:
        """Get all out-of-stock products."""
        return [p for p in self._products.values() if not p.is_in_stock()]

    def total_value(self) -> float:
        """Calculate total inventory value."""
        return sum(p.price * p.quantity for p in self._products.values())

    def count(self) -> int:
        """Return total number of products."""
        return len(self._products)
