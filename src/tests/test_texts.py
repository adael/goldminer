import unittest
import goldminer.texts as texts


class TestTexts(unittest.TestCase):

    def test_pick(self):
        result = texts.pick(texts.im_thirsty)
        self.assertIn(result, texts.im_thirsty)


if __name__ == "__main__":
    unittest.main()
