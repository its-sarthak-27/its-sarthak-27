# Troubleshooting
- Missing images: check exact case-sensitive asset paths, root README and whether Git added the assets.
- Snake placeholder: run Contributions; inspect its log if GitHub API or permissions fail. A GitHub token with access is supplied automatically by Actions. Do not paste tokens into source.
- Failed push: allow the workflow to write repository contents and check branch protection; if direct pushes are prohibited, generate and review a separate PR manually.
- Cached images: wait for GitHub image caching to refresh.
- Animation not visible: the profile still presents complete text and static geometry. GitHub image hosts/browser policies may suppress motion.
- Stats differ from GitHub: this dashboard counts only public owned non-fork repositories; primary languages count repositories, not code bytes, commits or expertise.
- Project not visible: verify public visibility and exact repository spelling. QuizNova AI was not returned in public repository metadata at build time, so no repo link is included.
- Existing workflows: archived profile files may still remain; disable duplicate workflows after reviewing them.
