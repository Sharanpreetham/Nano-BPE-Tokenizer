import unittest
from tokenizer import BytePairTokenizer

class TokenizerTests(unittest.TestCase):
    def test_roundtrip_unicode_and_unseen_text(self):
        t=BytePairTokenizer().train('banana bandana',12)
        for text in ['', 'a', 'aa', 'banana', 'Hello 🌏 నమస్తే', 'unseen punctuation!?']:
            self.assertEqual(t.decode(t.encode(text)),text)
    def test_two_remaining_tokens_are_merged(self):
        t=BytePairTokenizer().train('aa',1)
        self.assertEqual(t.encode('aa'),[256])
    def test_overlapping_pair_is_merged_left_to_right(self):
        t=BytePairTokenizer().train('aaa',1)
        self.assertEqual(t.encode('aaa'),[256,97])
    def test_empty_training_and_retraining(self):
        t=BytePairTokenizer().train('',100)
        self.assertEqual(t.encode('ab'),[97,98])
        t.train('aa',1).train('bb',1)
        self.assertEqual(t.encode('aa'),[97,97])

if __name__=='__main__': unittest.main()
