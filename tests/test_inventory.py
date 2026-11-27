import tempfile
import unittest
from pathlib import Path

from botw_optimizer.inventory import Inventory


class TestInventory(unittest.TestCase):

    def test_create_inventory(self):
        inventory = Inventory({"Apple": 4, "Wood": 14})
        self.assertEqual(inventory.quantities["Apple"], 4)

    def test_add_items(self):
        inventory = Inventory({"Apple": 4})
        inventory.add("Apple", 3)
        self.assertEqual(inventory.quantities["Apple"], 7)

    def test_add_new_item(self):
        inventory = Inventory()
        inventory.add("Hyrule Bass", 2)
        self.assertEqual(inventory.quantities["Hyrule Bass"], 2)

    def test_zero_removes_item(self):
        inventory = Inventory({"Apple": 4})
        inventory.set_quantity("Apple", 0)
        self.assertNotIn("Apple", inventory.quantities)

    def test_negative_quantity_rejected(self):
        with self.assertRaises(ValueError):
            Inventory({"Apple": -1})

    def test_non_integer_quantity_rejected(self):
        with self.assertRaises(TypeError):
            Inventory({"Apple": 2.5})

    def test_boolean_quantity_rejected(self):
        with self.assertRaises(TypeError):
            Inventory({"Apple": True})

    def test_empty_name_rejected(self):
        with self.assertRaises(ValueError):
            Inventory({"": 2})

    def test_save_and_load(self):
        original = Inventory({"Apple": 4, "Wood": 14})

        with tempfile.TemporaryDirectory() as folder:
            filename = Path(folder) / "inventory.json"
            original.save(filename)
            restored = Inventory.load(filename)

        self.assertEqual(restored.to_dict(), original.to_dict())

    def test_load_sample_inventory(self):
        sample = Path(__file__).parents[1] / "data" / "sample_inventory.json"
        inventory = Inventory.load(sample)

        self.assertEqual(inventory.quantities["Apple"], 4)
        self.assertEqual(inventory.quantities["Bokoblin Horn"], 53)
        self.assertEqual(len(inventory.quantities), 28)


if __name__ == "__main__":
    unittest.main()
