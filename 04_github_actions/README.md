# Assignment 4 — First GitHub Actions Workflow

1. Create a GitHub repository named `github-actions-first-workflow`.
2. Put `hello.yml` at `.github/workflows/hello.yml` (this pack already contains it).
3. Commit and push to the `main` branch:
```bash
git add .
git commit -m "Add first GitHub Actions workflow"
git push -u origin main
```
4. On GitHub, open the repository → Actions → `Hello Workflow`.
5. Open the latest run and inspect both step logs. A green check indicates success.

Concepts: workflow = automated process; event = push trigger; job = group of steps; step = individual action/command; runner = hosted machine executing the job.
