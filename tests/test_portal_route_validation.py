import unittest

from tools.validate_portal_routes import extract_nav_paths, route_for_nav_path


class PortalRouteValidationTests(unittest.TestCase):
    def test_extracts_nested_yaml_nav_targets(self):
        text = """site_name: Example
nav:
  - Start: index.md
  - Architecture:
      - Overview: architecture/README.md
      - Contracts: architecture/LAYER_CONTRACTS.md
  - Engineering:
      - Methods:
          - Control: docs/engineering/DETERMINISTIC_CONTROL.md
theme:
  name: material
"""
        self.assertEqual(
            extract_nav_paths(text),
            [
                "index.md",
                "architecture/README.md",
                "architecture/LAYER_CONTRACTS.md",
                "docs/engineering/DETERMINISTIC_CONTROL.md",
            ],
        )

    def test_maps_readme_to_directory_route(self):
        self.assertEqual(route_for_nav_path("architecture/README.md"), "architecture")

    def test_maps_regular_document_to_directory_route(self):
        self.assertEqual(
            route_for_nav_path("docs/engineering/DETERMINISTIC_CONTROL.md"),
            "docs/engineering/DETERMINISTIC_CONTROL",
        )

    def test_maps_root_index_to_root_route(self):
        self.assertEqual(route_for_nav_path("index.md"), "")

    def test_rejects_path_traversal(self):
        with self.assertRaises(RuntimeError):
            route_for_nav_path("../secrets.md")


if __name__ == "__main__":
    unittest.main()
