import tempfile
import unittest
from pathlib import Path

from youtube_transcript_tool.batch import read_batch_file


class BatchTest(unittest.TestCase):
    def test_read_batch_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "to_transcribe.txt"
            path.write_text(
                "# comment\n"
                "\n"
                '"https://www.youtube.com/watch?v=dQw4w9WgXcQ" "First Video Title"\n'
                '"https://youtu.be/2zZcXC-_UWA" "Second Video Title"\n',
                encoding="utf-8",
            )

            entries = read_batch_file(path)

        self.assertEqual(len(entries), 2)
        self.assertEqual(entries[0].line_number, 3)
        self.assertEqual(entries[0].url, "https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        self.assertEqual(entries[0].title, "First Video Title")
        self.assertEqual(entries[1].title, "Second Video Title")

    def test_read_batch_file_rejects_missing_title(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "to_transcribe.txt"
            path.write_text('"https://youtu.be/dQw4w9WgXcQ"\n', encoding="utf-8")

            with self.assertRaises(ValueError):
                read_batch_file(path)

    def test_read_batch_file_rejects_unclosed_quote(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "to_transcribe.txt"
            path.write_text('"https://youtu.be/dQw4w9WgXcQ" "Unclosed title\n', encoding="utf-8")

            with self.assertRaises(ValueError):
                read_batch_file(path)


if __name__ == "__main__":
    unittest.main()
