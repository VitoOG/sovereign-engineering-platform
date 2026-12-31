import unittest

from tools.stage_portal_content import (
    collection_id, document_route, git_blob_sha, rewrite_link_target, rewrite_markdown,
)


class PortalContentStageTests(unittest.TestCase):
    def setUp(self):
        self.files = {
            "architecture/README.md",
            "architecture/CANONICAL_ARCHITECTURE.md",
            "architecture/cps/README.md",
            "projects/golden-greens/README.md",
            "assets/diagram.svg",
            "library/spatial-product-system/README.md",
        }
        self.dirs = {
            "architecture", "architecture/cps", "projects", "projects/golden-greens",
            "assets", "library", "library/spatial-product-system",
        }

    def test_directory_style_routes(self):
        self.assertEqual(document_route("architecture/README.md"), "architecture")
        self.assertEqual(document_route("projects/golden-greens/README.md"), "projects/golden-greens")
        self.assertEqual(document_route("architecture/CANONICAL_ARCHITECTURE.md"), "architecture/CANONICAL_ARCHITECTURE")
        self.assertEqual(document_route("library/spatial-product-system/README.md"), "library/spatial-product-system")

    def test_collection_ids_match_routes(self):
        self.assertEqual(collection_id("architecture/README.md"), "architecture")
        self.assertEqual(collection_id("architecture/CANONICAL_ARCHITECTURE.md"), "architecture/CANONICAL_ARCHITECTURE")

    def test_markdown_links_use_pages_base_path(self):
        result = rewrite_link_target(
            "../CANONICAL_ARCHITECTURE.md#contracts", "architecture/cps/README.md",
            self.files, self.dirs, "/sovereign-engineering-platform",
        )
        self.assertEqual(result, "/sovereign-engineering-platform/architecture/CANONICAL_ARCHITECTURE/#contracts")

    def test_readme_links_resolve_to_directory_routes(self):
        result = rewrite_link_target(
            "golden-greens/README.md", "projects/README.md",
            self.files, self.dirs, "/sovereign-engineering-platform",
        )
        self.assertEqual(result, "/sovereign-engineering-platform/projects/golden-greens/")

    def test_asset_links_are_copied_under_assets(self):
        result = rewrite_link_target(
            "../../assets/diagram.svg", "architecture/cps/README.md",
            self.files, self.dirs, "/sovereign-engineering-platform",
        )
        self.assertEqual(result, "/sovereign-engineering-platform/assets/assets/diagram.svg")

    def test_root_relative_markdown_links_resolve(self):
        result = rewrite_link_target(
            "/projects/golden-greens/README.md#scope", "architecture/README.md",
            self.files, self.dirs, "/sovereign-engineering-platform",
        )
        self.assertEqual(result, "/sovereign-engineering-platform/projects/golden-greens/#scope")

    def test_external_links_are_unchanged(self):
        target = "https://github.com/example/repo/blob/abc123/file.md"
        self.assertEqual(rewrite_link_target(target, "architecture/README.md", self.files, self.dirs, "/base"), target)

    def test_dangerous_schemes_are_blocked(self):
        self.assertEqual(rewrite_link_target("javascript:alert(1)", "architecture/README.md", self.files, self.dirs, "/base"), "#")

    def test_fenced_code_is_not_rewritten(self):
        fence = chr(96) * 3
        text = f"{fence}md\n[example](CANONICAL_ARCHITECTURE.md)\n{fence}\n[real](CANONICAL_ARCHITECTURE.md)\n"
        result, count = rewrite_markdown(text, "architecture/README.md", self.files, self.dirs, "/base")
        self.assertIn("[example](CANONICAL_ARCHITECTURE.md)", result)
        self.assertIn("[real](/base/architecture/CANONICAL_ARCHITECTURE/)", result)
        self.assertEqual(count, 1)

    def test_multiline_script_block_is_removed(self):
        text = "Before\n<script>\nalert('unsafe')\n</script>\nAfter\n"
        result, count = rewrite_markdown(text, "architecture/README.md", self.files, self.dirs, "/base")
        self.assertNotIn("alert('unsafe')", result)
        self.assertIn("Before", result)
        self.assertIn("After", result)
        self.assertEqual(count, 0)

    def test_script_example_inside_fence_is_preserved(self):
        fence = chr(96) * 3
        text = f"{fence}html\n<script>example</script>\n{fence}\n"
        result, _ = rewrite_markdown(text, "architecture/README.md", self.files, self.dirs, "/base")
        self.assertIn("<script>example</script>", result)

    def test_blob_hash_uses_git_object_format(self):
        self.assertEqual(git_blob_sha(b"abc"), "f2ba8f84ab5c1bce84a7b441cb1959cfc7093b7f")


    def test_russian_markdown_links_stay_in_russian_locale(self):
        result = rewrite_link_target(
            "../README.md", "architecture/cps/README.md",
            self.files, self.dirs, "/sovereign-engineering-platform", locale="ru",
        )
        self.assertEqual(result, "/sovereign-engineering-platform/ru/architecture/")

    def test_russian_markdown_rewrites_internal_links_to_ru_routes(self):
        text = "[Архитектура](../README.md)\\n"
        result, count = rewrite_markdown(
            text, "architecture/cps/README.md", self.files, self.dirs,
            "/sovereign-engineering-platform", locale="ru",
        )
        self.assertIn("(/sovereign-engineering-platform/ru/architecture/)", result)
        self.assertEqual(count, 1)

if __name__ == "__main__":
    unittest.main()
