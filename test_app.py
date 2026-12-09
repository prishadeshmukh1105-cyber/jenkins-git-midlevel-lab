import unittest
from app import format_release_tag


class TestReleaseTag(unittest.TestCase):
    def test_main_release_tag(self):
        self.assertEqual(format_release_tag("main", "12"), "main-build-12")

    def test_feature_branch_slash_sanitized(self):
        self.assertEqual(
            format_release_tag("feature/login", "7"),
            "feature-login-build-7"
        )


if __name__ == "__main__":
    unittest.main()
