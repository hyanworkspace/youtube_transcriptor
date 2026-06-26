import unittest
from unittest.mock import patch

from requests.exceptions import SSLError

from youtube_transcript_tool.cli import _run_one


class CliTest(unittest.TestCase):
    def test_run_one_handles_network_error(self):
        with patch(
            "youtube_transcript_tool.cli.fetch_transcript",
            side_effect=SSLError("ssl failed"),
        ), patch("sys.stderr"):
            self.assertEqual(_run_one("https://youtu.be/dQw4w9WgXcQ", "Title", "en"), 1)


if __name__ == "__main__":
    unittest.main()
