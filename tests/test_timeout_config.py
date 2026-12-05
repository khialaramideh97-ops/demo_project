import unittest

from src.timeout_config import REQUEST_TIMEOUT, is_valid_timeout


class TimeoutConfigTests(unittest.TestCase):
    def test_default_timeout_is_positive(self):
        self.assertGreater(REQUEST_TIMEOUT, 0)

    def test_valid_timeout_is_accepted(self):
        self.assertTrue(is_valid_timeout(20))

    def test_zero_timeout_is_rejected(self):
        self.assertFalse(is_valid_timeout(0))


if __name__ == "__main__":
    unittest.main()
