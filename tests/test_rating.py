import unittest
from unittest.mock import patch

import generate_terminal as gt


class RatingTests(unittest.TestCase):
    def test_saved_value_used_when_api_has_none(self):
        with patch.object(gt, "fetch_codeforces_max_rating", return_value="N/A"):
            self.assertEqual(gt.codeforces_rating({"codeforces_max_rating": 1662}), "1662")

    def test_live_value_wins(self):
        with patch.object(gt, "fetch_codeforces_max_rating", return_value="1700"):
            self.assertEqual(gt.codeforces_rating({"codeforces_max_rating": 1662}), "1700")
