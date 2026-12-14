# 04 · Verification and CI/CD

**Design only.** No passing tests, production measurements, independent review or school sign-off are claimed. Start with [the progress table](05-progress.md). The 140 named A/B expectations are a starting set across 70 workflows. Add separate cases wherever a requirement has more behaviours.

## Turn a flow into tests

1. Write a Given, When, Then example for each business outcome before coding. Give it the workflow key and a suffix. Identify affected rule IDs, actors and data.
2. Enumerate states and draw all valid transitions, reverse changes, prohibited transitions, cancellation and expiry. For each permission include the closest related actor who must still be denied.
3. Build a decision table for combinations that affect outcomes. Include missing, minimum, exact threshold, maximum and just outside values.
4. Map all consumers. Assert what changes, what stays unchanged, how quickly each view refreshes and how to recover after interruption.
5. Automate at the lowest layer that proves the rule. Reproduce database races with separate PostgreSQL connections and synchronized starts. Add UI and multi-session checks for coupled behaviour. Track each test path, result and evidence in the associated review.

| Technique and tools | Concrete exercise | Required observation |
| --- | --- | --- |
| Unit and boundary · pytest | Compare 74.99%, 75% and zero eligible sessions | Use raw ratio. Exactly 75% is outside a below-75 rule. No denominator is unavailable. |
| Property-based | Generate exact payment allocations and reversals | Net applied never exceeds cleared funds or becomes negative. |
| Decision table | Active link × publication × export grant | Parent sees only a linked child's published result. Downloads require applicable right. |
| Integration · pytest-django | Roll back an attendance publication after creating the event | Neither publication nor notification survives. |
| API and contract | Validate OpenAPI response, missing field, stale edit and error redaction | Correct status and schema. Denied errors expose no protected record. |
| Component · Vitest and Testing Library | Toggle Present → Absent → Present, then refetch | Control and persisted response agree after each step. |
| State transition | Reject correction, approve a second, expire grant | No draft permission survives rejection or expiry. |
| Authorization and privacy | Seed unrelated guardians and teachers with adjacent roll numbers | Reads, edits, files, searches, jobs and counts exclude unauthorized data. |
| End to end · Playwright | Teacher, school administrator and guardian use separate sessions | Approval and republication have distinct visible effects. |
| Cross-module | End a guardian link after enqueue | Subsequent reads and dispatch exclude revoked records. |
| Concurrency | Two transport allocations for the last seat | One commits. The other gets a clear conflict. |
| Idempotency | Retry a receipt with a lost response | One posting, one receipt number, one set of allocations. |
| Failure recovery | Stop the worker between a provider call and local confirmation | Mark unknown and reconcile before sending again. |
| Regression | Fix an incorrect fee close | Failing example becomes permanent, including dashboard and report checks. |
| Mutation | Change the fee ceiling comparison or permission condition in a disposable test build | An appropriate test fails. Investigate surviving meaningful mutations. |
| Accessibility | Keyboard, focus, labels, error announcement, contrast and long Tamil labels | Complete key tasks on desktop and mobile with WCAG 2.2 AA as design target. |
| Exploratory | Change year, switch tabs, lose connectivity, restore session and try again | No silent overwrite or unrelated cached data. |
| Acceptance | Real school staff use agreed tasks without coaching | Record observed outcomes, problems and explicit acceptance or refusal. |

## Example of rule-level traceability

| Rule | Flow | Additional test ID | Oracle |
| --- | --- | --- | --- |
| BR-M05-08 | M05-01 | TC-M05-01-C | Both directions survive reload, unaffected learners unchanged |
| BR-M05-16 | M05-06 | TC-M05-06-C | Reject at grant expiry even with a valid draft |
| BR-M06-08 | M06-01 | TC-M06-01-C | If freeze wins a race, an edit fails without changing the queued revision |
| BR-M09-12 | M09-03 | TC-M09-03-C | Amount above due is rejected under the default rule |

## Environments and pipeline

| Trigger | Checks and actions | Blocker |
| --- | --- | --- |
| Local change | Format, type-check, run affected tests and inspect migrations | Broken affected test or unexpected schema drift |
| Pull request | Install locked dependencies, scan secrets and dependencies, lint, compile, unit and component suites, real PostgreSQL migrations and integration, contract check, build and core browser smoke | Failed required job, unresolved serious finding or missing behavioural evidence |
| Merge into main | Build one immutable candidate, record commit and digest, deploy isolated staging, run migration and smoke tests | Wrong configuration, failed readiness, broken sign-in or data mismatch |
| Scheduled / risk change | Full regression, properties, focused mutations, race suite, accessibility, recovery and load as applicable | Record and resolve regression before affected release |
| Production candidate | Review permissions, privacy, provider limits, rollback, UAT and [release decision](releases/TEMPLATE.md) | Unapproved candidate, unresolved critical access/data issue or missing recovery evidence |
| Approved production | Promote tested digest, apply compatible migrations, verify health and business outcomes, observe alerts | Stop rollout on integrity failures, unexpected sends or failed smoke |

Use short branches and protected main where supported. Restrict workflow tokens and production secrets. Never expose production credentials to pull-request runs. Aim for 80% baseline automated coverage with separate behaviour gates for critical rules. Document metric scope, missing paths and approved exceptions. Percentage alone cannot prove the reverse toggle or correct authorization.

## Performance and reliability experiment

Seed one synthetic school with 1,500 learners and 60 learners in the largest test section. Run k6 against authorized staging with delivery disabled. Start with 10 active sessions, ramp to 100 over five minutes, hold for 15 and recover for five. Proposed active mix is 30 teachers, 60 parents and 10 office users. Exercise a morning autosave and submission burst, then repeat with an export running. Measure browser timing separately on a defined device and network.

| Indicator | Working target | Evidence |
| --- | --- | --- |
| Common API p95 | Under 500 ms for agreed endpoints | Per-route timings, errors, samples and slow queries |
| Common interactive page | Under 2 seconds under recorded conditions | Browser trace, device, network and cache state |
| M20 freshness | Attendance within 30 seconds, other metrics within 15 minutes | Compare commit time and visible revision |
| Monthly availability | 99.5% target | Agree probe and maintenance accounting. Track externally. |
| Recovery | At most 15 minutes lost, service recovered within 2 hours | Timed isolated restore including files and queues |

Check integrity after load. No duplicate posting, lost attendance revision, double-booked slot or unauthorized read is acceptable. Log actual CPU, DB waits, disk usage, worker backlog and recovery time. Repeat after tuning. Request an independent security review and school UAT before handling live records.
