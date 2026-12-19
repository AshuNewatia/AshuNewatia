import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ProfileLinkTests(unittest.TestCase):
    def test_workflow_badge_targets_repository_not_user_profile(self):
        data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
        repository = data["repository"]
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        expected = f"https://github.com/{repository}/actions/workflows/profile.yml/badge.svg"
        self.assertIn(expected, readme)
        self.assertNotIn("https://github.com/AshuNewatia/actions/workflows/profile.yml/badge.svg", readme)


    def test_portfolio_url_is_in_data_and_readme(self):
        data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
        portfolio = "https://ashunewatia.is-a.dev/"
        self.assertEqual(data["portfolio"], portfolio)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f'href="{portfolio}"', readme)
        self.assertIn("[ PORTFOLIO ↗ ]", readme)
        self.assertIn("PORTFOLIO-ENTER_SYSTEM", readme)

    def test_every_local_readme_image_exists(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        image_sources = re.findall(
            r"<img\b[^>]*?src=['\"]([^'\"]+)['\"]",
            readme,
            flags=re.IGNORECASE | re.DOTALL,
        )
        for source in image_sources:
            if source.startswith(("./", "assets/")):
                path = ROOT / source.removeprefix("./")
                self.assertTrue(path.is_file(), f"Missing README image: {source}")


if __name__ == "__main__":
    unittest.main()
