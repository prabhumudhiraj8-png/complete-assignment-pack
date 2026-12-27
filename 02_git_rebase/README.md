# Assignment 2 — Git Rebase

## Goal
Create two feature commits, add a newer main-branch commit, and replay the feature commits on top of main.

## Steps
1. Create an empty GitHub repository named `git-rebase-practice`; clone it:
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/git-rebase-practice.git
cd git-rebase-practice
```
2. Create a starting file and push main:
```bash
echo "# Git Rebase Practice" > README.md
git add README.md
git commit -m "Create project"
git push -u origin main
```
3. Create feature branch:
```bash
git switch -c feature
```
4. Create `feature.txt` containing `Feature: first change`, then:
```bash
git add feature.txt
git commit -m "First feature commit"
```
5. Add `Feature: second change` on a new line in `feature.txt`, then:
```bash
git add feature.txt
git commit -m "Second feature commit"
```
6. Return to main and add a separate commit:
```bash
git switch main
```
Add `Main branch update` as a new line in README.md, then:
```bash
git add README.md
git commit -m "Update main branch"
git push origin main
```
7. Update remote-tracking references and rebase feature onto latest main:
```bash
git fetch origin
git switch feature
git rebase origin/main
```
8. Inspect history:
```bash
git log --oneline --graph --all
```
9. Push feature branch:
```bash
git push -u origin feature
```
If Git says the feature branch was already pushed before rebase, use `git push --force-with-lease origin feature` only for this personal practice branch.

## If a conflict occurs
Edit the conflicted file and remove conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`), keeping the intended final content. Then:
```bash
git add <resolved-file>
git rebase --continue
```
To cancel the rebase safely:
```bash
git rebase --abort
```
Never force-push a shared branch without coordinating with collaborators.
