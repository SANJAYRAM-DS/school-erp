# 03 · Architecture and engineering decisions

**Proposed design for one installation.** Platform decisions Q253–301 guide this document. Use [the decision form](templates/decision.md) to change a boundary and [the runbook](ops/01-runbook.md) to operate it.

## Components

```mermaid
flowchart TD
    Browser["One web app"] --> Edge["NGINX and TLS"]
    Edge --> Static["Vite assets"]
    Edge --> API["Django and DRF"]
    API --> Domain["Module services"]
    Domain --> School["School PostgreSQL"]
    Domain --> Files["Private files"]
    Operator["Restricted operations"] --> Control["Installation metadata"]
    Operator --> Setup["Provisioning job"]
    Setup --> School
    School --> Worker["Outbox worker"]
    Worker --> Adapter["WhatsApp adapter"]
    Worker --> Files
    Adapter --> Callback["Authenticated callback"]
    Callback --> API
```

Deploy a modular monolith. React, TypeScript, Tailwind, TanStack Query, React Hook Form and Zod handle user interaction. Bundle Tamil and English fonts after checking their licenses. Use domain-specific Django apps and explicit service calls. Give one module ownership of each business write. Import read models through stable selectors. Keep installation metadata isolated from school records. Do not depend on a transaction spanning both databases.

| Owner | Writes | Consumers |
| --- | --- | --- |
| M21 | Accounts, authorizations, approval metadata, audit, file references | All modules |
| M04, M03 | Calendar, sections, subjects, staff and effective teaching grants | Rosters, attendance, homework, exams and timetable |
| M01, M02 | Applications, person identity, dated placements and family links | Every learner-facing feature |
| M05 | Drafts, publications and corrections | M08, M12, M20, M22 |
| M06, M12 | Homework revisions, notifications, recipient delivery and complaints | Parent inbox and management status |
| M07, M08 | Released results and versioned cards | Parent downloads, management and exports |
| M09 | Charges, payments, receipts, reversals and collections | M17, M18 source reconciliation and M20, M22 summaries |
| M11, M15 | Timetable, cover and leave | M03 workload, M05 cover and absence references |
| M17, M18 | Stock ledger, vehicles and trip assignments | Approved M09 charge request and reports |
| M20, M22 | Materialized counts, jobs, schedules and private artifacts | Authorized readers only |

## Identity, authorization and data protection

Resolve one expected host from deployment configuration. Reject unknown hosts. Serve browser and API on the same origin. Use HTTPS and secure HttpOnly session cookies, suitable SameSite policy and CSRF validation on unsafe browser requests. Rotate sessions on sign-in and privilege changes. Apply the 30-minute idle default, revocation on suspension, single-use recovery, failure throttling and alerts. Restrict operator routes separately from the public app.

For each action require an active identity, action permission, current relationship, eligible state and allowed fields. Apply this before list counts and downloads. On writes recheck under the selected transaction boundary. Random identifiers are references only. Portal visibility never confers data access. Bind background work to a scoped service identity and validate the original entitlement again. Deny missing policy. Track support access with approver, purpose and end time.

| Actor | Permitted example | Explicit denial |
| --- | --- | --- |
| School administrator | Create academic records and decide eligible corrections | Own approval, changing audit history |
| Principal or delegated reviewer | Publish authorized results and review requests | Unrelated protected fields without grant |
| Correspondent | Authorized aggregate views | Receipt edits from dashboard |
| Class lead | Daily attendance in every active lead section | Other sections and unassigned subject marks |
| Subject teacher | Homework and marks for assigned section and subject | Class-wide lead authority by implication |
| Cover teacher | Explicit period and date | Future days or unassigned rights |
| Parent | Linked child published data and leave | Another family, staff notes, draft marks |
| Accountant | Record and reconcile approved payments | Self-approved reversal |
| Stock or transport staff | Scoped operations | General financial access |
| ATG support | Authorized time-limited intervention | Permanent learner browsing |

This draft treats application MFA as deferred pending confirmation. Record the remaining risk and review privileged access before going live. Protect provider, repository and server administration accounts with separate strong controls and MFA where available. Use synthetic data in non-production. Keep raw personal data and secrets out of Git, logs, screenshots, AI prompts and queue metadata.

For approved application, student and staff documents, validate purpose, allowed content, declared size, actual format and owner. Quarantine unreviewed uploads. Keep random storage names outside the public web root, encrypt stored data, restrict service credentials and authorize every download. Disable student photo and homework upload paths. Review retention, access and school obligations before importing real records.

## API and transaction rules

- Use versioned REST at `/api/v1` with OpenAPI. Document schemas, required and nullable fields, enums, authorization, query filters, pagination, examples, idempotency and error responses. The module files show one principal route per workflow. Operations endpoints are private or implemented as equivalent restricted commands.
- Use opaque public UUIDs, exact integer paise, decimal scores, ISO dates, UTC instants and Asia/Kolkata school-day cutoffs. Keep academic and financial periods independent. Prefer half-open effective ranges with explicit end rules.
- Return 200 on reads or completed updates, 201 on creation and 202 for accepted jobs with status lookup. Use 400 for field validation, 401 for a missing or invalid session under the chosen handler, 403 for forbidden actions, 404 when hiding object existence, 409 for state/version conflicts, 429 for throttling and 503 for temporary unavailability. Confirm actual DRF responses with contract tests.
- Return a safe stable error code, translated message key, correlation ID and permitted field errors. A stale update can return `{"code":"stale_revision","requestId":"demo-4","reload":true}`. Never disclose another person's current value in an error.
- For critical commands persist key, action, actor, request hash and result pointer. Same key and body returns the prior authorized result. A changed body under the same key is a conflict. Recheck access before replaying private data. Back the logical guarantee with unique constraints.
- Validate state and version under a transaction. Lock the small set of contested rows in a consistent order. Commit the domain write, audit entry and outbox together. Use explicit retry bounds for transient failures. No external API calls inside the transaction.
- API and worker releases must accept the previous schema during rollout. Expand, backfill, verify, switch readers and contract only after rollback compatibility is no longer needed. Index from real filters and inspect query plans using synthetic data.

## Example event and UI contract

| Event | Durable identity | Consumer behaviour | Failure handling |
| --- | --- | --- | --- |
| Attendance published | Sheet and revision | Invalidate parent, M20, M22 and M08 views. Schedule eligible M12 alert. | Compare latest revision before send. Preserve original publication. |
| Homework preparation | Recipient, school day and channel | Freeze eligible revisions once, group siblings as approved, recheck authorization | Unknown delivery stays unresolved until reconciled. Do not blindly retry. |
| Fee posted | Payment and receipt | Refresh due, close and management totals | Look up original operation and reprint same receipt. |
| Guardian ended | Relationship and version | End access immediately and invalidate cached private reads | Cancel ineligible jobs and recheck downloads. |
| Result superseded | Exam and revision | Rebuild dependent report and metrics | Keep stale file labelled with its original issue version. |

Use one layout with role-specific navigation and a visible class, year or child context. Prefer labelled controls, visible focus and keyboard operation. Include neutral loading, empty, denied, stale and offline states. On a successful mutation refresh the affected query keys and refetch active views on focus. Poll attendance summary within the 30-second target, or invalidate sooner. Clear private caches on logout or account switch. Only essential draft recovery is eligible for limited offline use. If device storage cannot protect the draft, use an explicit online-only fallback and document that limitation.

## Hosting, cost and background work

The selected [Contabo Cloud VPS 4](https://contabo.com/en/vps/) baseline is four shared vCPU, 8 GB RAM, 100 GB SSD and a 200 Mbps port. Confirm exact order, region and ongoing invoice before deployment. One host is a failure domain. Availability and recovery are targets until measured. Do not presume an independent backup destination or a second staging machine is included.

| Budget to test on 8 GB | Starting allowance |
| --- | --- |
| OS, proxy, containers, logging | 1.25 GB |
| PostgreSQL including working connections | 2 GB |
| Application processes | 1.5 GB |
| One bounded background process | 0.75 GB |
| Optional broker | 0.5 GB |
| Burst, caches and safety margin | 2 GB |

These are trial allowances. Check actual process memory, DB connection count, disk I/O and peak exports before tuning. Keep staging independent from production data, secrets and capacity. Budget for database growth, uploads, logs, temporary exports and WAL. Trigger planning at 70% disk usage and urgent action at 85% as initial thresholds.

Start with a PostgreSQL outbox, one scheduled dispatcher, short claims with leases, deliberate backoff, retry limits, deduplication and manual review for unknown results. Keep the outbox authoritative if adding Celery. Never publish the same work simultaneously through two independent dispatchers.

- [NGINX Open Source](https://nginx.org/en/) and [Celery](https://github.com/celery/celery/blob/main/LICENSE) can be self-hosted without a software licence fee subject to the licence terms. CPU, memory and operations still cost money.
- [Redis licensing](https://redis.io/legal/licenses/) depends on version. Redis 8 offers three license choices. Select and document applicable terms before enabling it. Adopt a broker only if a measured need, available resources and operating budget justify it.
- Use private encrypted storage on the chosen server as a provisional starting point. Require independent encrypted backups. External object storage and paid managed services need their own selection and budget.
- Leave live sends disabled until the school confirms WhatsApp sender ownership, templates, recipient policy, actual provider prices and spending limits. Internal portal notices share hosting resources.

## Design review references

[OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [File upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) · [Multifactor authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html) · [PostgreSQL continuous archiving](https://www.postgresql.org/docs/current/continuous-archiving.html)
