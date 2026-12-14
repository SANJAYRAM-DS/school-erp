# ATG Techz · School ERP

School ERP for one independent installation. Read [Start here](START-HERE.md) and the [current checkpoint](docs/learning/CURRENT.md) for the implemented scope and verification status.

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

Inspect the staged diff. Exclude identifying files and secrets even if they do not match these patterns. Set your Git name and email if necessary. Then run `git commit -m "Record single-school ERP scope and build plan"`. The project owner authorized a public source repository. Keep school data and operational credentials outside it.

## Repository structure to add in Phase 02

| Folder | Responsibility | First proof |
| --- | --- | --- |
| backend | Django project, DRF, school domain apps, migrations, pytest | Liveness and readiness distinguish database loss |
| frontend | React, Vite, TypeScript, Tailwind and shared components | English and Tamil page displays the service state |
| e2e | Browser journeys with synthetic role fixtures | A fresh browser can load the first page |
| infra | Container definitions, reverse proxy, staging and deployment configuration | Rebuild from a clean checkout |
| .github/workflows | Checks, build and release workflows | Demonstrate a deliberate test failure blocking a merge |
| docs | Decision history and operating guides | Links lead to the current scope and workflow |

## Run the foundation locally

The versioned Python lock is `backend/requirements.txt`. The frontend uses `frontend/package-lock.json`. [Phase 02 evidence](docs/learning/phase-02.md) records which commands have been verified.

With Docker Compose available, copy `.env.example` to `.env` and replace the placeholder values with local-only credentials. Then run these commands from the repository root. The compose profile is for synthetic local use and binds the web port to loopback.

```powershell
docker compose up --build -d
Invoke-RestMethod http://127.0.0.1:8080/api/v1/health/live
Invoke-RestMethod http://127.0.0.1:8080/api/v1/health/ready
docker compose down
```

For native development, install Python 3.12, Node.js and PostgreSQL. Create two empty development databases and set `ERP_SECRET_KEY` plus `ERP_SCHOOL_DB_NAME`, `ERP_SCHOOL_DB_USER`, `ERP_SCHOOL_DB_PASSWORD`, `ERP_CONTROL_DB_NAME`, `ERP_CONTROL_DB_USER` and `ERP_CONTROL_DB_PASSWORD`. Each DB also accepts its own `_HOST` and `_PORT` override, defaulting to `127.0.0.1:5432`. Run the backend and frontend in separate terminals from the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
Set-Location backend
..\.venv\Scripts\python.exe -m django check --settings=erp.settings
..\.venv\Scripts\python.exe -m unittest discover -s tests -v
..\.venv\Scripts\python.exe -m django runserver 127.0.0.1:8000 --settings=erp.settings
```

```powershell
Set-Location frontend
npm ci
npm run build
npm run dev
```

The frontend proxies `/api/` to the backend. Open the Vite URL and switch between English and Tamil. Stop native servers with Ctrl+C. Phase 02 has no domain schema migrations or fixture import steps.

When changing behaviour, update the module, rule, contract and test mapping in the same branch. Use [the progress record](docs/05-progress.md) for handoff between sessions. Never claim an external review for a solo self-review.
