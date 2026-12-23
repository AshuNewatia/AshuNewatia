# Profile setup

1. Copy the contents of this folder, including `.github`, into the root of your `AshuNewatia/AshuNewatia` repository. Commit and push.
2. In GitHub **Settings → Actions → General → Workflow permissions**, allow read and write permissions if the activity workflow cannot commit. On the Actions tab, run **Update cyberpunk profile** manually for the first snapshot. The consolidated job runs hourly. Failed activity fetches leave the previous snapshot untouched; profile generation and diagnostics still run.
3. Review the project repository links in `README.md`, add exact campus project and live demo links, screenshots or GIFs, and verified outcomes when available. Replace the LinkedIn contact or add an email if desired. Pin your selected repositories on your GitHub profile.
4. Add descriptions and READMEs in each project repository separately. Archive or delete a repository only after reviewing it in GitHub settings. These external repositories cannot be changed by copying this profile ZIP.

## Files
- `README.md`: profile, project links, and activity markers. The activity block is replaced by the workflow; edit the rest freely.
- `assets/waneella.gif`: workspace animation shown in the README.
- `data.json`: profile text and `codeforces_max_rating`, the backup shown if the Codeforces API gives no rating.
- `scripts/update_analytics.py`: fetches and validates GitHub data, then updates the marked activity block.
- `.github/workflows/profile.yml`: single scheduled generator, test, diagnostics, and publish pipeline.
- `scripts/diagnostics.py`: validates profile data and generated SVG assets before publishing.
- `tests/test_telemetry.py`: unit tests for activity calculations and validation.

The old duplicate `.github/workflows/generate-terminal.yml` has been removed so only one workflow writes generated profile assets. If copying over an older version, delete the old unused files: `assets/analytics.svg`, `assets/circuit.svg`, `assets/header.svg`, `assets/hero.svg`, `assets/language-signal.svg`, `assets/telemetry.json`, and `scripts/generate_art.py`. Copying files alone does not delete old files from Git.

The activity counts cover the last 365 UTC dates. Repositories are public and exclude forks. Stars count stars on those original public repositories and are hidden when zero. The activity snapshot comes from GitHub GraphQL or the public contribution calendar fallback; private activity visibility depends on GitHub's settings and token access. Badge images use an external service.


### Portfolio link

Set the `portfolio` field in `data.json` to your public HTTPS portfolio URL. The README generator renders it as a cyberpunk navigation link and profile badge, and diagnostics verify that the configured URL appears in the generated README.
