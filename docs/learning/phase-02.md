# Phase 02 · Deployable foundation

## 1. Outcome and status

Phase 02 foundation verified. The user authorized a public GitHub repository. GitHub Actions builds images and tests the exact artifacts on a separate runner with a fresh synthetic stack. The staging stack lives for the smoke job. Persistent staging hosting remains unconfigured.

## 2. Before → After

| Before | After | Impact |
| --- | --- | --- |
| Design only | HTTP liveness and readiness probes | Operators can distinguish a running app process from verified database connectivity |
| No browser application | English/Tamil status page with retry | Developer can demonstrate ready and unavailable UI states |
| No reproducible build configuration | Python and npm lockfiles, Dockerfiles, Compose and CI definition | Build and smoke commands are defined. Hosted execution is pending |

## 3. Files to open

1. [Health views](../../backend/erp/views.py) · `live` and `ready`.
2. [Health integration tests](../../backend/tests/test_health.py) · `HealthTests` exercises both PostgreSQL connections.
3. [Browser shell](../../frontend/src/main.tsx) · `ServiceStatus` reads same-origin readiness and switches language.
4. [Compose stack](../../compose.yml) · Two separate PostgreSQL services and one loopback NGINX entry point.
5. [Foundation workflow](../../.github/workflows/foundation.yml) · Builds and checks the synthetic stack.

## 4. How it works

The browser calls `/api/v1/health/ready` on its current origin. Vite proxies the path during native development, and the Docker stack defines an equivalent NGINX route. Django checks both database aliases with `SELECT 1`. A database error returns a generic 503 and keeps details outside the response. Liveness remains database-independent.

## 5. Why this approach

Readiness measures a service’s ability to handle requests that require dependencies. Liveness measures whether the process can respond. A single process-only check is simpler, but would report success while database-backed requests fail. Keeping separate checks lets an operator observe the outage without interpreting it as a crashed application. This foundation checks connectivity. Application schema verification belongs with the first migration.

## 6. Proof and gaps

| Check | Expected | Observed | Result |
| --- | --- | --- | --- |
| `python -m django check --settings=erp.settings` | Valid configuration | Zero issues | PASS |
| `python -m unittest tests.test_health.HealthTests.test_postgresql_readiness` with control DB port `1` | Positive readiness assertion fails | One failure, 503 versus expected 200 | FAIL · deliberate |
| `python -m unittest discover -s tests -v` with restored configuration | Both DBs ready, failure of either leaves liveness at 200, readiness returns 503 and then recovers | Two methods passed on PostgreSQL 18.4. Both database failure subcases passed | PASS |
| `npm run build` | Type-check and production bundle succeed | Vite built 28 modules | PASS |
| `Invoke-RestMethod http://127.0.0.1:4173/api/v1/health/ready` and `Invoke-WebRequest -UseBasicParsing http://127.0.0.1:4173/` | Built HTML and readiness on the same origin | Preview returned bundled HTML and ready JSON | PASS · local |
| Playwright Core with installed headless Chrome on the local preview | English and Tamil contexts independently show readiness | English desktop and 375 px Tamil sessions passed. Tamil set the document language while English stayed selected in the other context | PASS · local |
| `git clone --no-local` followed by native backend tests and `npm ci && npm run build` | A fresh checkout can test and build locally | Clean checkout of `1ad850a` passed both backend tests and built from the npm lockfile. Backend reused the verified local virtual environment | PASS · local |
| WSL Docker Compose 2.32.4 · `docker compose up --build --detach`, NGINX curl smoke and `docker compose exec -T -e PYTHONPATH=/app backend python -m unittest discover -s /tmp/erp-tests -v` | Build both images from locks, route UI and readiness through NGINX, pass real DB integration tests | Both images built from the clean checkout plus build-context ignore files. Both HTTP checks succeeded after startup retry. Both containerized tests passed. The synthetic stack was stopped afterward | PASS · local |
| [Hosted build and isolated staging](https://github.com/SANJAYRAM-DS/school-erp/actions/runs/49364973358) | Both jobs pass using the same images | Image build, transfer, PostgreSQL tests and NGINX smoke passed | PASS |
| [Deliberate failure run](https://github.com/SANJAYRAM-DS/school-erp/actions/runs/49365118883) and [verification PR](https://github.com/SANJAYRAM-DS/school-erp/pull/1) | Wrong assertion fails and required check blocks merge | Staging job failed and GitHub reported merge state blocked. Correct assertion restored in 4c78305 | PASS · gate proof |
| Migrations and rollback | Migration and compatible rollback evidence as applicable | No domain migration or staged release in this phase | NOT RUN |

No domain module writes were introduced. Native verification used a disposable loopback PostgreSQL cluster with synthetic empty databases. Docker defines separate services and credentials. Stage and browser preview are separate evidence.

## 7. Try it yourself

From the repository root, compare the probe handlers.

```powershell
Select-String -Path backend/erp/views.py -Pattern 'def live|def ready|SELECT 1|status=503'
```

Predict which handler can respond successfully if the control database is down.

## 8. Checkpoint

See [CURRENT.md](CURRENT.md). Phase 03 starts access and isolation with M21-01.
