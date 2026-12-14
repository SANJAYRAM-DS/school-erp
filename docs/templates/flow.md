# Workflow specification

Draft • Record actual results only. Keep secrets and personal data out of Git.

## Identity

Flow ID, actor, business outcome, dependencies, approved rule IDs, explicit exclusions and ready condition.

## Actions and state

Initial conditions, normal path, reverse edit, invalid transition, approval, cancellation, expiry and final state.

## Who can act

Role, school, class, relationship, field restrictions and what happens if permission changes midway.

## Interface and data

Sketch, Tamil strings, keyboard path, contract examples, errors, constraints, index, migration, concurrency and retry.

## Impact

Name each portal, report, job, cache, export, audit and notification. Specify the deadline and what must remain unchanged.

## Failure and recovery

Lost response, duplicate, stale tab, failed write, worker outage and how users see recovery.

## Verification

Given, When, Then examples before implementation. Add actual tests, candidate, evidence, gaps and result after implementation.

## Copy for each record

Use a unique ID. Replace Pending with observations or a reasoned N/A. Link to restricted evidence by safe reference only.

| Field | Entry |
| --- | --- |
| Reference | M__-__ |
| Q / BR / REQ links | Pending |
| Actors and denied relationship | Pending |
| Preconditions and fixture | Pending |
| Normal, reverse and invalid paths | Pending |
| UI states and wireframe | Pending |
| API contract, data and migration | Pending |
| Transactions, idempotency and races | Pending |
| Other views, audit and background effects | Pending |
| A / B and extra tests | Pending |
| Readiness and actual evidence | Pending |

## Illustrative example · M05-05 · Decide correction

Given a locked sheet and a pending request, when an eligible independent admin approves, then one scoped grant is created. A concurrent rejection must not reverse that decision. A linked parent continues seeing the last publication.

Example only. No execution, approval or incident is implied.
