import unittest

from section_art import rank_info


class RankTests(unittest.TestCase):
    def test_expert_progress(self):
        self.assertEqual(rank_info(1662)[:3], ("EXPERT", "CANDIDATE MASTER", 238))

    def test_boundary(self):
        self.assertEqual(rank_info(1600)[0], "EXPERT")
        self.assertEqual(rank_info(1599)[0], "SPECIALIST")
