# Phase 00 · Product boundary and planning baseline

## 1. Outcome and status

Complete on 2026-12-14 (Asia/Kolkata). The product is a customized English and Tamil browser ERP for one single-branch private school in Tamil Nadu, sized for 100–1,500 students. One installation has dedicated school data and isolated installation metadata. One developer owns the build. Delivery date and actual school identity are unknown.

## 2. Before → After

| Area | Before | After | Affected users and boundaries |
| --- | --- | --- | --- |
| Work queue | Two roadmaps supplied | Active phase gates and workflow order reconciled | All roles retain the 17-module scope and stable requirement IDs |
| Repository | Planning files present in the extracted layout | Local `main` records the baseline and ignore rules | Developer uses the existing pack root. Source paths and links are preserved |
| Demonstration | Candidate milestones in scope | First internal product demo identified below | ATG operator and synthetic school administrator. Real school acceptance remains pending |

The current [roadmap](../../ROADMAP.md) controls gates 00–17 and [progress](../05-progress.md) controls workflow order. The older roadmap beside the pack contributes workflow-sized delivery, acceptance-first design, real integration evidence, immutable release artifacts, controlled rollout, compatible rollback and recovery drills. Its multi-school build queue and 22-module release target are obsolete. The ten legacy-only IDs are M10-01–02, M13-01–02, M14-01–02, M16-01–02 and M19-01–02. Phase 11 is the synthetic school-day rehearsal. Phase 08 covers collections and refunds, Phase 12 inventory, and Phase 13 transport.

Excluded modules are M10 Expenses, M13 Certificates, M14 ID Cards, M16 Library and M19 Visitors. Collections and refunds, academic report cards, internal record identifiers and stock receipts remain inside their owning modules. Student portal, student photos, homework attachments and payroll are excluded. Teachers may lead multiple classes and teach assigned class-subject pairs only. Homework is text-only, freezes when digest preparation begins and is consolidated into one evening digest per authorized destination.

## 3. Files to open

1. [Scope](../01-scope.md) · Product and success criteria, then Scope changes.
2. [Roadmap](../../ROADMAP.md) · Phase gates and included work order.
3. [Progress](../05-progress.md) · Phase 03 starting rows and Non-feature gates.
4. [M21](../modules/M21.md) · Provisioning and session acceptance cases.
5. [Current checkpoint](CURRENT.md) · Verified baseline and next authorization.

## 4. How it works

First internal product demonstration targets the scope’s first technical slice. In a synthetic installation, an authorized ATG operator provisions one school and the initial school administrator signs in. An interrupted setup can resume without duplicate database, invite or administrator. An invalid host and a suspended identity are refused, and an unrelated account cannot read restricted objects. Phase 02 owns the preceding technical foundation exercise. Phase 03 owns implementation and evidence for this product demonstration.

| Requirement | Rules | Future evidence |
| --- | --- | --- |
| REQ-M21-01 | BR-M21-09, BR-M21-13, BR-M21-14 | TC-M21-01-A/B cover safe resume and invalid host |
| REQ-M21-02 | BR-M21-01–08, BR-M21-12 | TC-M21-02-A/B cover single-use recovery, suspension and redaction |
| REQ-M21-03 | BR-M21-09–12 | TC-M21-03-A/B cover installation mismatch, unrelated guardian read and delegation ceiling. Real roster relationships follow in Phase 04 |

## 5. Why this approach

Traceability ties each stable workflow ID to one planned outcome and its checks. Counting module headings alone is faster, but can miss omitted, duplicated or reordered workflows. Comparing the ordered roadmap queue and the module ID sets helps prevent stale scope from reaching implementation. The original document layout was retained so existing relative links continue to resolve.

The documented stack remains the design baseline. Contabo is a capacity target pending invoice, region and measured performance. Celery and Redis remain conditional on measured workload, operating budget and applicable license. Review entries in the [decision register](../02-rules.md) remain open. Actual school contacts, approval delegation, signed prices, minimum and billable count, grace period, retention, provider invoices, backup and messaging spend, taxes and support terms are unknown. INR 45,000 setup and INR 10 per active learner per month are provisional planning inputs. The school owner and delegated contacts confirm school rules and commercial terms before affected work.

## 6. Proof and gaps

| Check | Expected | Observed | Result |
| --- | --- | --- | --- |
| PowerShell and `rg` comparison of Phase headings, register, progress, module headings and both roadmap queues | 18 gates, 17 modules, 70 active workflows in the same order, 80 legacy workflows | All counts matched. Exact active order and spec ID set matched. All ten removed IDs belonged to the five excluded modules | PASS |
| Search scope and current module files for deferred IDs and names | Deferred references describe exclusions only, with no required deferred module | The matches were the five exclusion rows. Reviewed the architecture ownership map and retained scope boundaries | PASS |
| `git status --short --branch` before init | Detect any existing repository | Pack and parent were outside a repository. Git was available by absolute executable path | PASS |
| `git check-ignore`, `git diff --cached --check`, initial commit and `git status --short --branch` | Local history, applicable ignore rules and clean baseline | Local initial commit on `main`. Sensitive-path probes matched, `.env.example` stayed eligible and the worktree was clean | PASS |
| App tests, migrations, rollback, browser, hosted CI, staging and school approval | Later-phase evidence | Phase 00 is a documentation gate. Cross-module impact was reviewed against scope and ownership only | NOT RUN |

## 7. Try it yourself

In PowerShell run `Set-Location E:\erp\docs` and `(Select-String -Path docs/05-progress.md -Pattern '^\| M\d{2}-\d{2}').Count`. Expect 70. Then run `Select-String -Path docs/05-progress.md -Pattern '^\| M(10|13|14|16|19)-'`. Predict what the second command prints before running it. Expected output is empty.

## 8. Checkpoint

School and operating facts remain unknown. See [CURRENT.md](CURRENT.md). Phase 01 designs first admin creation, valid sign-in, suspension and no-permission cases after `NEXT 01`.
