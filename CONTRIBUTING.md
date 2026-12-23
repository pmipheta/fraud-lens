# Branch and PR workflow

This repository has two long-lived branches:

- **develop** — everyday integration branch; work here or on short feature branches from it
- **main** — protected production branch; Render deploys main, not develop

Do not push directly to main. Use main only through a pull request.

## Workflow

~~~powershell
# start from the latest main
git switch main
git pull --ff-only origin main

# create a short-lived branch
git switch -c feat/short-description

# edit, test, and commit
python -m pytest -q
git add .
git commit -m "feat: describe the change"

# push the branch and open a pull request
git push -u origin feat/short-description
gh pr create --base main --title "..." --body "..."
~~~

Wait for the **test** CI check to pass, then squash-merge the PR. Feature branches can be deleted manually if no longer needed.

## Rules enforced on main

- Pull request required before merging
- Required CI status check: test
- Branch must be up to date before merge
- Admin enforcement enabled
- Squash merges only; linear history required
- Force pushes and deletions blocked
- Auto-delete on merge is disabled so long-lived branches are retained; delete temporary branches manually if desired

## Suggested branch prefixes

- feat/ — new features
- fix/ — bug fixes
- docs/ — documentation only
- chore/ — maintenance, dependencies, CI
- experiment/ — model/data experiments that may not merge

Branches are safe for experiments; main is the production branch used by Render.
