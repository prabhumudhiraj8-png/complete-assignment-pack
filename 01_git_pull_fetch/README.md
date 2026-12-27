# Assignment 1 — Git Pull and Fetch

## Goal
Practice pushing a local change, making a remote-only change, fetching it, and then pulling it.

## Steps
1. On GitHub, create an empty repository named `git-pull-fetch-practice`. Do not add a README.
2. Open VS Code terminal and run (replace username):
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/git-pull-fetch-practice.git
cd git-pull-fetch-practice
```
3. Create `student.py` with:
```python
print("Hello, Git Pull and Fetch!")
```
4. Commit and push:
```bash
git add student.py
git commit -m "Add student Python file"
git push -u origin main
```
5. On GitHub, open `student.py`, click Edit, add this line, and commit the change:
```python
print("This line was added directly on GitHub.")
```
6. Back in terminal:
```bash
git fetch origin
git status
```
At this point the remote change is downloaded as a remote-tracking update, but your working file is not yet updated.
7. Apply the remote change:
```bash
git pull origin main
```
8. Verify:
```bash
git log --oneline
```
Open `student.py`; both print statements should be present.

## Expected learning
`git fetch` downloads remote commits and updates remote-tracking references without merging them into the current branch. `git pull` fetches and integrates the remote changes.
