"""Validate generated profile inputs and outputs before publishing."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def check(condition, message):
    if not condition:
        raise RuntimeError(message)
    print(f"::notice::{message}")

def main():
    data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    for key in ("name", "title", "bio", "github", "linkedin", "portfolio"):
        check(isinstance(data.get(key), str) and data[key].strip(), f"data.json: {key} is present")
    repository = data.get("repository", "")
    check(bool(re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository)), "data.json: repository uses OWNER/REPOSITORY format")
    portfolio = data["portfolio"]
    check(bool(re.fullmatch(r"https://[^\s<>]+", portfolio)), "data.json: portfolio is a valid HTTPS URL")
    check(len(data.get("roles", [])) == 3, "Profile has exactly three roles")
    check(len(data.get("projects", [])) == 3, "Three featured projects are configured")
    for project in data["projects"]:
        check(all(project.get(k) for k in ("name", "summary", "url")), f"Project metadata valid: {project.get('name', 'unnamed')}")
        check(project["url"].startswith("https://"), f"Project URL uses HTTPS: {project['name']}")

    template = (ROOT / "terminal.template.svg").read_text(encoding="utf-8")
    placeholders = set(re.findall(r"{{([A-Z0-9_]+)}}", template))
    allowed = {"NAME", "TITLE", "BIO", "CF_RATING", "LAST_UPDATED", "ROLE_1", "ROLE_2", "ROLE_3"}
    check(placeholders <= allowed, "SVG template placeholders are recognized")

    for relative in ("terminal.svg", "assets/profile-terminal.svg", "assets/toolkit.svg", "assets/section-01.svg", "assets/section-02.svg", "assets/section-03.svg", "assets/section-04.svg", "assets/mission-01.svg", "assets/mission-02.svg", "assets/mission-03.svg"):
        path = ROOT / relative
        check(path.is_file() and path.stat().st_size > 0, f"Generated asset exists: {relative}")
        ET.parse(path)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    check(readme.count("<!-- GITHUB-TELEMETRY:START -->") == 1, "README has one telemetry start marker")
    check(readme.count("<!-- GITHUB-TELEMETRY:END -->") == 1, "README has one telemetry end marker")
    expected_badge = f"https://github.com/{repository}/actions/workflows/profile.yml/badge.svg"
    check(expected_badge in readme, "README workflow badge points to the profile repository")
    check(portfolio in readme, "README contains the configured portfolio link")
    check('href="' + portfolio + '"' in readme, "README has a clickable portfolio destination")
    for image_src in re.findall(r"<img\b[^>]*?src=['\"]([^'\"]+)['\"]", readme, flags=re.IGNORECASE | re.DOTALL):
        if image_src.startswith(("./", "assets/")):
            local_asset = ROOT / image_src.removeprefix("./")
            check(local_asset.is_file(), f"README image exists: {image_src}")
    print("CYBERPUNK DIAGNOSTICS: ALL CHECKS PASSED")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, ET.ParseError) as error:
        print(f"::error::DIAGNOSTICS FAILED: {error}", file=sys.stderr)
        raise SystemExit(1)
