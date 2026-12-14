# Onboarding and live-data migration

One school, one branch, one production installation. No real people or files are included. Use [the runbook](01-runbook.md) and [release record](../releases/TEMPLATE.md) alongside this guide.

## A. Gather decisions before import

| School contact | Confirm | Proof to retain securely |
| --- | --- | --- |
| Principal or owner | School identity, board, grades, academic year, holidays, approval delegation and final go-live authority | Dated configuration approval |
| Academic coordinator | Working days, submission deadline, corrective rights, homework cutoff, assessment rules, promotion and transfer exceptions | Agreed examples and sample results |
| Office | Mandatory admission fields, identity matching, family verification, authorized sensitive corrections and retention | Signed field mapping |
| Accounts | Opening dues, prior collections, numbering, fine and discount policy, refund authority and cash close | Reconciled opening balances |
| Communication owner | Sender, language, guardian permission, spending cap and escalation route | Approved test destinations and fallback |
| Operator | Region, domain, budget, backup storage, incident contacts and maintenance window | Verified readiness and isolated restore evidence |

Do not collect a student photo. Limit incoming data to required fields. Use an authorized secure transfer path with expiry, access logging and a deletion schedule. Keep all source files out of the repository.

## B. Prepare import batches in dependency order

| Order | Dataset | Match or verify | Reject or hold |
| --- | --- | --- | --- |
| 1 | Year, calendar, classes, sections, subject choices | School-approved labels and periods | Duplicate section, date outside school year |
| 2 | Staff and teaching map | Stable employee reference and class-subject-date grant | Overlapping primary assignment or unknown subject |
| 3 | Learners and placements | Prior reference mapped to permanent ID and dated section | Ambiguous match, missing class or overlapping placement |
| 4 | Families | Verified guardian identity and effective relationship | Shared number alone, unverified link or wrong learner |
| 5 | Fees | Unique source line, category, period, arrears and paid status | Double-counted opening amount, ambiguous payment or negative due |
| 6 | Attendance and results if contracted | Eligible calendar date, cohort, status and source version | Invalid score, unexplained missing day or unknown pupil |
| 7 | Stock and transport | Opening movement, trip, direction, dated seat and rate | Unknown unit, over-capacity assignment or duplicate fee |
| 8 | Portal access and delivery | Named roles, scoped approvals, verified contacts and consent | Expired authority, missing sender policy or unresolved recipient |

Create a versioned mapping and preview hash. Record source checksum, batch ID, source row identifier, mapped fields, validation result and reviewer. A source change invalidates approval. Review duplicates without guessing from a similar name. Commit accepted rows deterministically. Keep a restricted error report. Replaying an unchanged batch adds zero records.

**Sample proof** — 10 input rows comprise 7 accepted, 2 rejected and 1 reviewed duplicate. Replay the accepted seven and expect zero extra enrollments. Correct the two rejected entries as a linked follow-up. Verify nine unique accepted rows plus one duplicate disposition. Match fee totals in paise by student, period and payment state.

## C. Run school acceptance with synthetic records first

- [ ] Teacher assigned to two lead sections changes attendance both ways, requests a correction and republishes after approval.
- [ ] Principal declines a request, approves a different one and checks the dashboard and exports.
- [ ] Parent switches between two linked children, cannot see an unrelated child and receives one authorized digest at the test destination.
- [ ] Subject teacher attempts an unassigned subject, enters an absent result and verifies the published report after a correction.
- [ ] Accountant posts a partial payment, reprints the same receipt and verifies close after an approved reversal.
- [ ] Office rehearses admission, class move, promotion, staff leave, cover, stock return and a route change.
- [ ] Participants complete key tasks in English and Tamil. Capture observed errors, fixes and retests in role-specific [guides](../templates/training.md).

## D. Cutover

1. Obtain a release decision and source cutoff from the designated school contact. Agree a paper fallback and a way to reconcile activity during interruption.
2. Back up current state. Verify source totals, freeze or track late changes, import into the intended installation and keep outbound messages paused.
3. Compare enrollment by section, active staff, linked children, open dues, receipts, recent publications, seat assignments and stock quantities. Resolve every unexplained variance.
4. Enable a limited staff group. Test access, denial, search and a read-only report. Open family access only after relationships and published information are confirmed. Enable external dispatch last.
5. Observe the first attendance period, homework digest and collection close. Log issues, ownership, school confirmation and the first support review. Transfer product operation using the runbook.

## E. Year change and exit

Preview promotions and exceptions. Preserve stable identifiers and historical enrollments. Rehearse twice, compare prior-year reports and verify no repeated fee charges. If the agreement ends, verify the authorized requester, export approved data with totals and integrity information, revoke access, stop scheduled work, resolve retention obligations and record disposal or hold decisions.
