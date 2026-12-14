# Build roadmap · From an empty folder to operating the school

Use the phase number to decide **when**. Use the [progress rows](docs/05-progress.md) to decide **what next**. A module can appear in several phases. The elapsed time depends on actual implementation and school review.

## First five work sessions

1. Extract the files and follow [the first commit](README.md). Review [scope](docs/01-scope.md) and keep M10, M13, M14, M16 and M19 deferred.
2. Select M21-01 and M21-02. Copy [the flow form](docs/templates/flow.md) for the first setup. Decide who can create the initial admin and how an interrupted installation resumes.
3. Read [architecture](docs/03-architecture.md) and [verification](docs/04-verification.md). Sketch sign-in and denial. Define synthetic fixtures, positive and negative tests, database constraints and a recovery case.
4. Scaffold the minimum backend, frontend, PostgreSQL and pipeline. Implement readiness, one integration test and a bilingual service status page. Make a failing test block the branch check, fix it, and exercise staging.
5. Build M21-01 through its service, migration, restricted operation, status screen and tests. Commit actual results in [progress](docs/05-progress.md). Continue to sign-in only after safe retry works.

## Phase gates

### 00 · Confirm the product boundary

Record the one-school boundary, current exclusions, actual school contact and unknown costs. Create Git history.

**Exit evidence** — Read the scope without finding a dependency on a deferred module.

### 01 · Design the first working slice

Specify first admin creation, valid sign-in, suspended access and no-permission state. Choose initial domain data, API envelope and wireframes.

**Exit evidence** — One permitted and one denied example are testable before code.

### 02 · Build the deployable foundation

Create a private repo, local containers, Django settings, two database boundaries, frontend shell and CI. Test a health endpoint through the same origin. Deploy to isolated staging with synthetic data.

**Exit evidence** — A clean checkout passes. A failing assertion blocks integration. A missing DB makes readiness fail safely.

### 03 · Access and school isolation

Implement provisioning, sessions, scoped permissions, audit and a practice export using synthetic data.

**Work order** — M21-01 · M21-02 · M21-03 · M21-04 · M22-01.

**Exit evidence** — Run setup twice and suspend the first test user. No duplicate or residual access.

### 04 · School setup and first real roster

Start with year, section, staff and learner placement. Add family links, assignment checks, the first roster, totals and report.

**Work order** — M04-01 · M03-01 · M03-02 · M04-02 · M02-01 · M02-02 · M21-05 · M02-03 · M20-01 · M22-02.

**Exit evidence** — Three pupils in 6A. Two authorized sections for one lead. Unrelated parent denied.

### 05 · Attendance from draft to corrected report

Build attendance in the listed order. Include the management view after initial submission, then rejection, approval, expired grant, republication and reports. Use a fake delivery sink.

**Work order** — M05-01 · M05-02 · M05-03 · M20-02 · M05-04 · M05-05 · M05-06 · M05-07 · M22-03.

**Exit evidence** — Run the three-session walkthrough. Both directions of mark change and stale-tab recovery pass.

### 06 · Admission and full student lifecycle

Protect private files first. Add online and walk-in admissions, approval, import with retry, guardian edits, transfers and withdrawal.

**Work order** — M21-06 · M01-01 · M01-02 · M01-03 · M01-04 · M02-04 · M02-05.

**Exit evidence** — Reconcile preview against committed identities and prove a dated class move.

### 07 · Parent communication and homework

Build portal inbox, homework text and posting status, then mock delivery, scheduled digest, attendance notifications and complaint handling.

**Work order** — M12-01 · M06-01 · M06-02 · M12-02 · M06-03 · M05-08 · M12-03 · M20-03.

**Exit evidence** — Only one eligible digest per destination. A revoked link is excluded. A timeout is reconciled.

### 08 · Fees and collection reconciliation

Create plan versions, exact balances, adjustment rules, collection, receipt, approved reversal, close and management totals.

**Work order** — M09-01 · M09-02 · M09-03 · M09-04 · M09-05 · M20-04 · M22-04.

**Exit evidence** — Reconcile a known partial payment and refund. Repeat after a lost response.

### 09 · People, leave, timetable and teaching plans

Finish staff files and attendance, leave, cover and timetable. Link workload, lessons and pending actions.

**Work order** — M03-03 · M15-01 · M03-04 · M11-01 · M11-02 · M03-05 · M04-03 · M20-05.

**Exit evidence** — Cover ends on time. No self-approval, duplicate balance debit or timetable clash.

### 10 · Exams, results and analytics

Create exams and marks, import validation, verification and publication. Add corrected results, bilingual report cards and scoped analytics.

**Work order** — M07-01 · M07-02 · M07-03 · M08-01 · M08-02 · M20-06 · M22-05.

**Exit evidence** — Verify grade thresholds and draft confidentiality. Repeat the report after a correction.

### 11 · Rehearse school operations

Run a synthetic school day from admission through morning attendance, fee receipt, corrected mark and evening digest. Simulate worker failure.

**Exit evidence** — Record one trace per business event. Counts, approvals, fees and restored sends reconcile. This phase adds no module.

### 12 · Inventory

Receive approved stock, distribute and return items, record damage and low stock. Enable only approved fee links.

**Work order** — M17-01 · M17-02.

**Exit evidence** — Two competing issues cannot take the same remaining stock.

### 13 · Transport

Register trips and vehicle expiry checks. Add seat changes and effective route fee approval.

**Work order** — M18-01 · M18-02.

**Exit evidence** — No over-capacity trip or overlapping charge after transfer.

### 14 · School-wide reconciliation and rollover

Unify dashboards and reports, preview promotion, archive the old year, carry approved items and rehearse installation recovery.

**Work order** — M20-07 · M22-06 · M02-06 · M04-04 · M21-07.

**Exit evidence** — Repeat rollover. No new duplicates. Old-year reports remain reproducible.

### 15 · Verify the release candidate

Freeze a candidate. Run regression, authorization, accessibility, load, import, backup recovery and school UAT. Resolve blockers.

**Exit evidence** — Obtain an evidence-backed decision using the release template.

### 16 · Import and launch

Follow school onboarding and runbook. Freeze source data, import the signed delta, reconcile totals, enable roles and observe first live tasks.

**Exit evidence** — Confirm first attendance, fee close and allowed delivery. Establish support ownership.

### 17 · Operate and improve

Monitor cost, failures, service targets, backups, access expiry and provider changes. Rehearse recovery and retest critical flows.

**Exit evidence** — Log real service reviews and update this plan for subsequent changes.


## Repeat for every workflow

| Order | Work | Update |
| --- | --- | --- |
| 1 | Confirm actor, exception, scope and impacts | Rules, module and [decision](docs/templates/decision.md) if changed |
| 2 | Write acceptance, reverse action, denial, retry and edge cases | [Flow](docs/templates/flow.md) and test IDs |
| 3 | Sketch mobile and desktop, agree state machine and API | Module and OpenAPI |
| 4 | Migrate only required tables. Add integrity and service tests, route, then UI. | Source, migration and schema reference |
| 5 | Connect readers, jobs, audit, stale states and recovery | Impact list and integration tests |
| 6 | Exercise browsers, inspect diff, run CI and stage | [Review](docs/templates/review.md) and [defect](docs/templates/defect.md) where needed |
| 7 | Attach results, note unresolved risks and update the user path | Progress, [training](docs/templates/training.md), [release](docs/releases/TEMPLATE.md) when shipping |

For an incident use the [runbook](docs/ops/01-runbook.md) and [incident form](docs/templates/incident.md). For new data or a new term, use [school onboarding](docs/ops/02-school-onboarding.md).
