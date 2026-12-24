import unittest
from unittest.mock import Mock

from ck_pro.agents.model import MessageTruncator


class MessageTruncationTest(unittest.TestCase):
    def test_images_survive_text_budget_exhaustion(self):
        truncator = MessageTruncator.__new__(MessageTruncator)
        truncator.tokenizer = Mock()
        truncator.tokenizer.encode.side_effect = lambda text, **kwargs: list(text)
        truncator.tokenizer.decode.side_effect = "".join
        image = {"type": "image_url", "image_url": {"url": "example.png"}}
        parts = [{"type": "text", "text": "abcdef"}, image,
                 {"type": "text", "text": "later"}, image]
        messages = [{"role": "user", "content": parts}]
        for budget in (0, 3, 6):
            with self.subTest(budget=budget):
                result = truncator.truncate_message_list(messages, budget)
                kept = result[0]["content"]
                self.assertEqual([p for p in kept if p["type"] == "image_url"], [image, image])
                self.assertEqual(truncator._count_text_tokens(kept), budget)
                self.assertEqual(parts[0]["text"], "abcdef")
