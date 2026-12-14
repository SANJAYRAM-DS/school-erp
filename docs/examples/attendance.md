# Worked example · M05 attendance correction

**Synthetic example only. No test has run.** See [M05](../modules/M05.md), [M20](../modules/M20.md) and [M22](../modules/M22.md).

**Before coding** write one original requirement. A teacher who notices an incorrect absence must be able to request a scoped correction. The last published attendance stays visible until an authorized resubmission. A late arrival may be a different school policy. Do not silently equate the two.

| Event | Teacher view | Admin view | Linked parent | Persistence rule |
|---|---|---|---|---|
| Mark all, switch A2 to Absent | Saved draft | Class pending | No new publication | Test reverse change too |
| Submit | Locked v1 | 2 present, 1 absent | Absent | One submitted sheet |
| Request | Pending | One open request | Absent | No direct update |
| Reject | Locked and reason | Request closed | Absent | No edit grant |
| Approve a new request | Editable for this sheet | Approved | Absent | No published change |
| Save correction | Draft shows Present | Published 2 and 1 | Absent | Separate draft |
| Resubmit | Locked v2 | 3 present, 0 absent | Present | Grant consumed, prior record retained |

**One contract example.** The approval operation takes request ID, decision, base revision and operation key. Determine the school and actor from trusted membership. Verify the current request state, grant scope and authorization at write time. Concurrent approval and rejection have one committed winner. Approval does not itself edit attendance.

| Test ID | Layer | Expected |
|---|---|---|
| AT-01 | UI and persistent read | Present → Absent → Present survives each save and reload |
| AT-02 | Integration | Submit twice after lost response. One publication, one logical submission event |
| AT-03 | API | Unassigned teacher, invalid host or former guardian is denied. No change to protected data |
| AT-04 | Database | Two parallel decisions yield one final state. No partial grant after rollback |
| AT-05 | Browser | Teacher, admin and parent sessions agree within agreed refresh bounds. Old tab cannot overwrite |
| AT-06 | Report | Three prior eligible days with two present. Today's absence gives 50%. Correction gives 75%. Fresh PDF and Excel match |
| AT-07 | Background job | Correction follows agreed notification policy. No attempt to erase a message already delivered |
| AT-08 | Boundary | Just before, at and after draft or grant expiry. Check holidays, late entry and zero eligible days |

If monthly export still says 50%, check the requested file revision, job and source summary cutoff before changing the write logic. Record build, fixture, expected vs observed, minimal reproduction and fix test. Keep history for the earlier publication.


## State model

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Draft : Change and save
    Draft --> Locked : Submit complete sheet
    Locked --> Pending : Request with reason
    Pending --> Locked : Reject with reason
    Pending --> Reopened : Approve scoped grant
    Reopened --> Locked : Expire or revoke
    Reopened --> Reopened : Save correction draft
    Reopened --> Locked : Publish next revision
```

The published revision remains readable during Pending and Reopened. Drafts expire 15 minutes after last successful save under the proposed default. The 30-minute grant uses an independent clock. Draft autosave cannot extend the grant. A grant can expire while a draft is still fresh.

## Run the scenario in three browser contexts

Seed fictitious pupils A1, A2, A3 in 6A and B1 in 6B. Assign T1 as 6A and 7B lead and Maths teacher in 8A. Give T2 only 6B. G1 is verified for A2 and G2 only for B1. Use a separate admin account. Keep external delivery disabled.

| School time | Action | Expected database and UI result |
| --- | --- | --- |
| 09:00 | T1 opens the working-day roster | 3 unmarked rows. Office shows pending. |
| 09:01 | Mark all, change A2 to Absent and pause 5 seconds | Saved draft with updated version, no parent publication. |
| 09:02 | Reload, switch A2 to Present, save, reload and set Absent again | Both transitions persist. A1 and A3 remain Present. |
| 09:04 | Submit and simulate a lost response | One revision v1. Replay returns v1. G1 sees Absent. M20 shows 2 present and 1 absent within 30 seconds. |
| 09:06 | T1 requests correction. Admin rejects with reason. | No edit grant. T1 sees rejection. Parent and summary remain unchanged. |
| 09:10 | New request approved by admin | Named grant for T1 and v1 until 09:40. No new publication. T2 remains denied. |
| 09:12 | T1 saves Present for A2 | Draft differs from parent view by design. No correction message yet. |
| 09:13 | T1 republishes | v2, grant consumed, sheet locked. G1 sees Present. Confirm 3 present, zero absent. Rebuild export. |

Run alternate branches on fresh fixtures. At 09:39:59 submit a fresh draft with a valid grant. At exactly 09:40 reject an unconsumed grant. Refresh a draft without renewing authority. Simulate concurrent admin decisions and a delayed offline save. In each case compare the latest publication, grant state, history and outbox.

## API example for M05-05 and M05-06

A synthetic approval request uses `POST /api/v1/attendance-requests/{id}/decisions` with a stable operation key. Resolve the base revision from the stored request.

```json
{"verdict":"approve","version":2,"reason":"Verified against class register"}
```

Example response after the approval transaction commits.

```json
{"decision":"approved","grantId":"example-grant","expiresAt":"2026-07-15T09:40:00+05:30"}
```

On `POST /api/v1/attendance/{id}/republish` send the grant reference, base revision and draft version. Under lock, validate the actor, current assignment, roster, publication and unconsumed grant. Save the new snapshot, audit delta and outbox entry together. Return the committed revision. If the transaction fails, preserve v1 and avoid a false success notification.

## Independent checks

- **Attendance** — 2 present out of 3 prior eligible days plus today's absence yields 2/4 = 50%. After correction 3/4 = 75%. At a strict threshold below 75%, the low-attendance flag clears. Three consecutive eligible absences are a separate test. A non-working day cannot create an absence.
- **Homework** — publish two subjects, leave a third in draft and revise one before the 18:00 preparation. Freeze once per authorized destination. Run two schedulers. Expect one digest with the two latest eligible texts. If a guardian is revoked after preparation, re-evaluate before dispatch. Never deliver a stale frozen payload to an unauthorized recipient.
- **Fees** — charge ₹2,000 less ₹200 concession leaves ₹1,800. Collect ₹600 cash and verified UPI ₹700. Approve a linked ₹100 cash refund that reopens dues. Net applied is ₹1,200. Outstanding is ₹600. Opening cash of ₹500 becomes ₹1,000. A replayed receipt changes none of these numbers.
