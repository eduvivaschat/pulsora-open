import unittest

from preflight import validate


class TestPreflight(unittest.TestCase):
    def setUp(self):
        self.brief = {
            "title": "Original sample",
            "source": "Creator-owned sample",
            "rights_basis": "Original work",
            "width": 1080,
            "height": 1920,
            "human_approved": True,
        }

    def test_valid(self):
        self.assertEqual(validate(self.brief), [])

    def test_approval(self):
        self.brief["human_approved"] = False
        self.assertIn("Human approval required", validate(self.brief))

    def test_dimensions(self):
        self.brief["width"] = True
        self.assertIn("Invalid width", validate(self.brief))

    def test_rights(self):
        self.brief["rights_basis"] = ""
        self.assertIn("Missing rights_basis", validate(self.brief))

    def test_type(self):
        self.assertTrue(validate([]))


if __name__ == "__main__":
    unittest.main()
