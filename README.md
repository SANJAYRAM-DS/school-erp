# ATG Techz · School ERP

Planning baseline for one independent installation. Read [Start here](START-HERE.md) first. All work is proposed. No running server, test implementation, production record or customer approval is included.

## First commit

In a **new** extracted ERP folder, check `git status` before initialization to avoid nesting inside an existing repository. In an existing repository, use its normal branch process instead. For a fresh repository, enter the following in PowerShell.

```powershell
git init -b main
@'
.env
.env.*
!.env.example
.venv/
__pycache__/
node_modules/
dist/
coverage/
*.pem
*.key
*.log
*.sql
*.dump
*.xlsx
uploads/
backups/
private/
'@ | Set-Content -Encoding ascii .gitignore
git add .gitignore README.md START-HERE.md ROADMAP.md docs
git diff --cached --stat
git diff --cached --check
git status
```

Inspect the staged diff. Exclude identifying files and secrets even if they do not match these patterns. Set your Git name and email if necessary. Then run `git commit -m "Record single-school ERP scope and build plan"`. Keep the remote private.

## Repository structure to add in Phase 02

| Folder | Responsibility | First proof |
| --- | --- | --- |
| backend | Django project, DRF, school domain apps, migrations, pytest | Liveness and readiness distinguish database loss |
| frontend | React, Vite, TypeScript, Tailwind and shared components | English and Tamil page displays the service state |
| e2e | Browser journeys with synthetic role fixtures | A fresh browser can load the first page |
| infra | Container definitions, reverse proxy, staging and deployment configuration | Rebuild from a clean checkout |
| .github/workflows | Checks, build and release workflows | Demonstrate a deliberate test failure blocking a merge |
| docs | Decision history and operating guides | Links lead to the current scope and workflow |

## Replace this section with tested commands

Pin runtime versions and lockfiles. Record every required environment variable name with fake values only. Document how to start the local database, run migrations, load disposable fixtures, start both services, check readiness, run each test suite, build static files and stop local services. Add worker setup when enabled. Demonstrate every command from a second clean checkout before treating it as onboarding guidance.

When changing behaviour, update the module, rule, contract and test mapping in the same branch. Use [the progress record](docs/05-progress.md) for handoff between sessions. Never claim an external review for a solo self-review.
