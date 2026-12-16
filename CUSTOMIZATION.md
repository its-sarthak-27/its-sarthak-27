# Customization
- config/profile.json: name, social links, skills and introductory terminal line.
- config/theme.json: dark/light color palettes and animation toggle.
- config/projects.json: featured work; repo is optional and should be a verified public repository name. Its absence deliberately prevents an invalid link.
- Update settings directly in the YAML schedules (UTC). Scheduled metrics and snake jobs never rewrite README content.
- To rebuild locally, install Python 3.10+ and from repository root run:
  ```sh
  python scripts/generate_assets.py
  python scripts/generate_metrics.py
  python scripts/render_readme.py
  python scripts/validate.py
  ```
  render_readme.py explicitly replaces README.md and preview/preview.html. Save manual edits first.
- Optional: run python scripts/fetch_profile.py to refresh public metrics. It uses only public, original repositories. API rate limits apply. Never commit a token.
- Preferences: remove unwanted sections from README manually. The animation toggle stops authored decorative motion; to disable the snake remove its picture or disable its workflow.
- Preview HTML is a local approximation of the GitHub rendering, not a deployed website.

## Optional contribution visuals
The manual **Optional contribution visuals** workflow uses the documented Pac-Man and 3D contribution actions. After successfully running it, add image paths from assets/generated/optional/ to the expandable section. Do not link them before they exist. These are optional because the primary profile is designed for readability. Review upstream code before running; these two upstream examples use moving refs, so pin to trusted commit SHAs when available. No PAT is required.
