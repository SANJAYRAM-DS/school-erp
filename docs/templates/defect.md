# Defect record

Draft • Record actual results only. Keep secrets and personal data out of Git.

## Reproduce

ID, priority, version, school alias, actor, synthetic fixture and smallest steps.

## Compare

Expected result and approved source, actual result and redacted proof.

## Fix

Failure boundary, affected records, root cause, patch and data repair if needed.

## Close

Regression test, retest version, downstream checks, responsible person and outcome.

## Copy for each record

Use a unique ID. Replace Pending with observations or a reasoned N/A. Link to restricted evidence by safe reference only.

| Field | Entry |
| --- | --- |
| Reference | BUG-___ |
| Severity and affected build | Pending |
| Fixture and exact steps | Pending |
| Expected versus observed | Pending |
| Scope and exposed information | Pending |
| Cause and fix commit | Pending |
| Data repair authority if required | Pending |
| Regression and retest evidence | Pending |

## Illustrative example · M05-01 · Reverse toggle

Mark all Present, set A2 Absent, save and reload. Set A2 Present, save and reload. If A2 stays Absent, compare the submitted value, persisted revision and refetched row. Verify both directions and unchanged siblings before closure.

Example only. No execution, approval or incident is implied.
