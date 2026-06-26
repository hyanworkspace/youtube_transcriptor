import unittest

from youtube_transcript_tool.render import render_markdown


class RenderMarkdownTest(unittest.TestCase):
    def test_render_markdown(self):
        result = render_markdown(
            "Example Title",
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "en",
            ["First paragraph.", "Second paragraph."],
        )

        self.assertEqual(
            result,
            "# Example Title\n"
            "\n"
            "Source: https://www.youtube.com/watch?v=dQw4w9WgXcQ\n"
            "Language: en\n"
            "\n"
            "## Transcript\n"
            "\n"
            "First paragraph.\n"
            "\n"
            "Second paragraph.\n",
        )


if __name__ == "__main__":
    unittest.main()
