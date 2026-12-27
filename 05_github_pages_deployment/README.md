# Assignment 5 — Automated Website Deployment with GitHub Pages

1. Create a repository named `github-pages-portfolio`.
2. Add `index.html` and `.github/workflows/deployment.yml`.
3. Push the files to `main`.
4. In GitHub: Settings → Pages → Build and deployment → Source → select **GitHub Actions**.
5. Open Actions and wait for `Deploy static portfolio to GitHub Pages` to finish successfully.
6. Open Settings → Pages to find the published URL.
7. Change the main heading in `index.html`, commit and push. Confirm a new Actions run succeeds and refresh the live site.

The workflow below uploads the repository root as a static site artifact and deploys it.
