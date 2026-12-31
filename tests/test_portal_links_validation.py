import tempfile
import unittest
from pathlib import Path

from tools.validate_portal_links import local_target


class PortalLinkValidationTests(unittest.TestCase):
    def test_base_prefixed_page_route(self):
        class FakePath:
            def relative_to(self, _):
                return Path("architecture/index.html")
        target = local_target(
            "/sovereign-engineering-platform/projects/golden-greens/",
            FakePath(),
            "/sovereign-engineering-platform",
        )
        self.assertEqual(target.as_posix().endswith("projects/golden-greens/index.html"), True)

    def test_base_prefixed_asset(self):
        class FakePath:
            def relative_to(self, _):
                return Path("index.html")
        target = local_target(
            "/sovereign-engineering-platform/assets/diagram.svg",
            FakePath(),
            "/sovereign-engineering-platform",
        )
        self.assertTrue(target.as_posix().endswith("assets/diagram.svg"))

    def test_relative_target_from_nested_page(self):
        class FakePath:
            def relative_to(self, _):
                return Path("architecture/overview/index.html")
        target = local_target("../CANONICAL_ARCHITECTURE/", FakePath(), "/base")
        self.assertTrue(target.as_posix().endswith("architecture/CANONICAL_ARCHITECTURE/index.html"))

    def test_external_and_anchor_links_are_skipped(self):
        class FakePath:
            def relative_to(self, _):
                return Path("index.html")
        self.assertIsNone(local_target("https://example.com", FakePath(), "/base"))
        self.assertIsNone(local_target("#section", FakePath(), "/base"))

    def test_root_relative_missing_base_is_rejected(self):
        class FakePath:
            def relative_to(self, _):
                return Path("index.html")
        with self.assertRaises(ValueError):
            local_target("/architecture/", FakePath(), "/base")

    def test_unsafe_scheme_is_rejected(self):
        class FakePath:
            def relative_to(self, _):
                return Path("index.html")
        with self.assertRaises(ValueError):
            local_target("javascript:alert(1)", FakePath(), "/base")


if __name__ == "__main__":
    unittest.main()
