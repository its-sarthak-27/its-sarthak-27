# Setup — GitHub profile
Your existing public profile repository is **its-sarthak-27/its-sarthak-27**. Back up and reuse it rather than creating a second repository.
1. Download and extract this archive.
2. Clone your profile repo in PowerShell or Git Bash: `git clone https://github.com/its-sarthak-27/its-sarthak-27.git`.
3. Open the cloned folder. Copy the contents of the extracted archive (including the hidden .github folder) into the clone. Do not replace its .git directory. Check whether old workflows edit the README or generate assets; disable or retire overlapping workflows deliberately, not unrelated files.
4. Run `git status`, inspect modifications, and then run:
   ```sh
   git add .
   git commit -m "Redesign developer profile"
   git push
   ```
5. Visit your profile. GitHub displays the root README of the public repository matching your username. If necessary, select **Share to profile**.
6. In repository Settings → Actions → General, ensure Actions are allowed; the two scheduled update workflows require contents write permission. Organization or repository policies may override it.
7. In the Actions tab, select **Refresh public metrics** → Run workflow; repeat for **Contributions**. Wait for successful execution. Both workflows commit generated assets to the current default branch when changes exist. No additional secret or paid service is required.
8. Check that the profile shows the contribution animation; open it in light and dark mode.
9. GitHub can pause scheduled actions in inactive public repositories. Manually rerun them if needed.

## If the profile repository does not exist
Create a public repository named exactly its-sarthak-27, add a README, and follow steps 2 onward.

## Documentation
- GitHub profile README: https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme
- Contribution animation: https://github.com/Platane/snk
- Read CUSTOMIZATION.md and TROUBLESHOOTING.md.
