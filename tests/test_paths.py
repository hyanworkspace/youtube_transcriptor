import unittest

from youtube_transcript_tool.paths import safe_filename


class PathsTest(unittest.TestCase):
    def test_safe_filename_removes_path_separators(self):
        self.assertEqual(safe_filename("A/B: C?"), "A_B_C")

    def test_safe_filename_replaces_spaces_with_underscores(self):
        self.assertEqual(safe_filename("Why European Power Markets"), "Why_European_Power_Markets")

    def test_safe_filename_rejects_empty_title(self):
        with self.assertRaises(ValueError):
            safe_filename("///")


if __name__ == "__main__":
    unittest.main()
