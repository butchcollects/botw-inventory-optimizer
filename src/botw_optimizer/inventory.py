"""Inventory data model for the BOTW optimizer."""

from dataclasses import dataclass, field
import json
from pathlib import Path


@dataclass
class Inventory:
    """Stores item names and quantities."""

    quantities: dict[str, int] = field(default_factory=dict)

    def __post_init__(self):
        if not isinstance(self.quantities, dict):
            raise TypeError("Inventory quantities must be a dictionary")

        cleaned = {}

        for name, quantity in self.quantities.items():
            if not isinstance(name, str) or not name.strip():
                raise ValueError("Item names must be non-empty strings")

            if name != name.strip():
                raise ValueError(f"Item name has extra whitespace: {name!r}")

            if isinstance(quantity, bool) or not isinstance(quantity, int):
                raise TypeError(f"Quantity for {name} must be an integer")

            if quantity < 0:
                raise ValueError(f"Quantity for {name} cannot be negative")

            if quantity > 0:
                cleaned[name] = quantity

        self.quantities = cleaned

    def set_quantity(self, name: str, quantity: int):
        """Set an item's quantity. Zero removes it from inventory."""

        updated = dict(self.quantities)
        updated[name] = quantity
        self.quantities = Inventory(updated).quantities

    def add(self, name: str, amount: int = 1):
        """Add items to the current quantity."""

        if isinstance(amount, bool) or not isinstance(amount, int):
            raise TypeError("Amount must be an integer")

        if amount <= 0:
            raise ValueError("Amount must be greater than zero")

        current = self.quantities.get(name, 0)
        self.set_quantity(name, current + amount)

    def to_dict(self) -> dict[str, int]:
        """Return a predictable, alphabetically sorted representation."""

        return dict(sorted(self.quantities.items()))

    @classmethod
    def from_dict(cls, data: dict) -> "Inventory":
        """Build an inventory from dictionary data."""

        return cls(data)

    @classmethod
    def load(cls, filename: str | Path) -> "Inventory":
        """Load inventory from a JSON file."""

        path = Path(filename)

        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Inventory JSON must contain an object")

        return cls.from_dict(data)

    def save(self, filename: str | Path):
        """Save inventory as readable JSON."""

        path = Path(filename)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(self.to_dict(), file, indent=2, ensure_ascii=False)
            file.write("\n")
