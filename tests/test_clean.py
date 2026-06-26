import unittest

from youtube_transcript_tool.clean import build_paragraphs, clean_segment_text
from youtube_transcript_tool.models import TranscriptSegment


class CleanTest(unittest.TestCase):
    def test_clean_segment_text(self):
        self.assertEqual(clean_segment_text("Hello&nbsp;<i>world</i>\nagain"), "Hello world again")

    def test_build_paragraphs_merges_segments(self):
        segments = [
            TranscriptSegment("This is the first"),
            TranscriptSegment("sentence. This is"),
            TranscriptSegment("the second sentence."),
        ]

        self.assertEqual(
            build_paragraphs(segments, target_length=200),
            ["This is the first sentence. This is the second sentence."],
        )

    def test_build_paragraphs_splits_long_text(self):
        segments = [
            TranscriptSegment("First sentence. Second sentence. Third sentence."),
        ]

        self.assertEqual(
            build_paragraphs(segments, target_length=20),
            ["First sentence.", "Second sentence.", "Third sentence."],
        )


if __name__ == "__main__":
    unittest.main()
