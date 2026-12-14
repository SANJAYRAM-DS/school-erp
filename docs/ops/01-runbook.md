# Operations runbook · One installation

**Rehearsal draft.** Fill actual contacts, dashboard links, infrastructure identifiers, approved maintenance window, encrypted backup destination and verified deployment commands in the restricted operations record. Keep credentials and identifying details outside this document. See [release approval](../releases/TEMPLATE.md).

## 1. Establish operating controls

| Frequency | Check | Action on failure |
| --- | --- | --- |
| Continuous | External HTTPS health, TLS expiry, error rate, request latency, service readiness and disk | Page the operator on outage or data risk. Preserve a correlation ID. |
| Every few minutes | Last successful WAL archive, file-copy lag, outbox age, stuck claims and delivery failures | Investigate lag before the 15-minute objective is breached. Pause risky changes. |
| Daily | Completed encrypted base backup, separate storage integrity, portal notices, pending classes and fee close | Resolve missing backups or control-total mismatch before further rollout. |
| Weekly | Dependency advisories, OS patches, failed logins, support expiry, resource growth and communication spend | Prioritize urgent fixes, revoke stale access and forecast capacity. |
| Monthly | Restore rehearsal, permissions, support backlog, costs, availability and billing count | Record actual restore times and fixes in a review. |
| Pre-major migration | Restore recent data to isolation, apply schema change and reconcile samples | Stop release if compatibility, data integrity or recovery is unproven. |

Log request ID, safe actor reference, event type, status, latency, version and service. Exclude passwords, session tokens, full contact information, uploaded contents and message bodies. Restrict operational logs separately from business audit. Track queue age, DB connections, lock waits, long queries, worker memory, retries and disk consumption. Use an independent uptime check where feasible.

## 2. Normal deployment

1. Select the tested immutable artifact, schema sequence and feature flags. Confirm UAT, migration rehearsal, recovery authority and maintenance notice. Schedule disruptive changes outside school hours.
2. Verify an independent recent backup, WAL continuity and file manifest. Record pre-release counts, sums and latest business revisions. Drain incompatible jobs. Keep inbound callbacks durable.
3. Apply compatible changes before code that needs them. Deploy the API, static files and matching worker. Keep risky flags disabled initially.
4. Check HTTPS, readiness, authorized sign-in, role denial, roster, latest attendance, last receipt lookup, report status and queue health. Avoid test financial postings or real messages in production.
5. Compare control totals, inspect errors and latency, then enable the approved flags one at a time. Capture the first school peak and daily close.

**Stop criteria** — exposure of protected data, duplicate receipts, incorrect totals, loss of saved changes, unexpected outgoing messages or sustained service failure. Restrict the affected function, preserve evidence and open an incident.

If compatible, roll back code to the known digest and reconcile jobs. For incompatible data changes, pause writes, assess a forward repair or isolated restore with the responsible owner. Do not replace live data with an older backup without reconciling intervening payments, messages, enrollments and approvals.

## 3. Backup and restore drill

Target recovery point is at most 15 minutes of data loss. Target recovery time is at most two hours to validated service. A daily backup alone cannot meet the first target. Use [PostgreSQL base backups and continuous WAL archiving](https://www.postgresql.org/docs/current/continuous-archiving.html). Protect both databases, application files, configuration and the necessary recovery keys through separate controlled processes.

1. Select encrypted storage in an independent failure domain. Restrict deletion rights. Confirm region and retention. The proposal is 30 days pending school policy. Protect keys separately and verify authorized recovery access.
2. Record backup ID, exact time, schema, app version, checksum, recovery target and last archived WAL. Ensure WAL ships even in low-traffic periods. Measure archive lag and test actual recoverability. Keep a matching file manifest and incremental copies within the recovery objective.
3. Start a timer. Prepare an isolated host with blocked external messaging, disabled schedules and no production callback or DNS binding. Restore the correct base, replay WAL to the agreed point and restore files and metadata consistently.
4. Validate the school identifier, account scope, enrollment totals, private file hashes, recent attendance revisions, grade versions and receipt sequences. Verify denied reads. Compare last recovered event to the expected cutoff.
5. Reconcile deliveries with the provider and fee references with the source records before enabling workers. Never resend an uncertain message or re-post an uncertain receipt automatically.
6. Record time to validated service, actual data gap, differences and corrective actions. For a rehearsal, retire the isolated copy securely. For a real incident, obtain cutover authority, preserve the previous state and monitor recovery.

If homework text expires earlier than backup retention, restrict backup access and reapply expiry and revocations before any restored copy serves users. Determine a compatible retention policy before launch.

## 4. Incident response

| Severity | Example | First action |
| --- | --- | --- |
| P0 | Suspected learner data exposure, corrupted payments or complete outage | Isolate affected access or writes. Notify authorized incident owner immediately. |
| P1 | School-wide submission failure or widespread duplicate sends | Pause the failing path and activate an agreed fallback. |
| P2 | One report unavailable, safe workaround exists | Preserve source version, schedule repair and verify regenerated output. |
| P3 | Minor display or translation issue | Log, prioritize and include in a planned change. |

Use the [incident record](../templates/incident.md). Establish one responsible contact and a next update time. Record decisions with time and timezone. Escalate disclosure obligations to the designated school and qualified privacy contacts. Use approved communications only. For serious incidents, review contributing conditions and prove the preventive change.

## 5. Symptom-based checks

- **Teacher sees stale attendance** — compare sheet ID, last published revision, requested date and roster version. Check permission changes, latest outbox entry and dashboard cutoff. Refresh projections from the publication without editing marks.
- **Payment response lost** — query the operation key and original receipt. Hold new entry until the posting outcome is known. A verified reversal needs its own approval.
- **Digest late or uncertain** — compare the frozen recipient batch, consent, allowance, dispatch claim and provider acknowledgement. Retry only known eligible failures.
- **Storage pressure** — pause large exports, expire eligible temporary files, check WAL archival and plan capacity. Preserve financial evidence, unarchived WAL and recovery material.
- **Staff departure** — suspend the account, revoke sessions and support grants, reassign pending work, check export jobs and preserve lawful history.
