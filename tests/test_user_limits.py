import unittest

from src.user_limits import MAX_USERS, has_capacity


class UserLimitTests(unittest.TestCase):
    def test_max_users_is_positive(self):
        self.assertGreater(MAX_USERS, 0)

    def test_capacity_exists_below_limit(self):
        self.assertTrue(has_capacity(MAX_USERS - 1))

    def test_no_capacity_at_limit(self):
        self.assertFalse(has_capacity(MAX_USERS))


if __name__ == "__main__":
    unittest.main()
