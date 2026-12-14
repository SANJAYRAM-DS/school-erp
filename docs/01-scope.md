# 01 · Scope baseline

## Product and success criteria

One customized web ERP for one single-branch private school in Tamil Nadu, designed for 100–1,500 students. One developer, no fixed delivery date. English and Tamil browser interfaces. Use one installation, separate school data and an isolated installation metadata database. Do not build a multi-school management service.

The school should be able to close attendance, publish homework, collect and reconcile fees, run examinations and manage other agreed operations with a visible audit trail. The first demonstration is narrower than the commercial release.

| Milestone | Evidence to seek |
| --- | --- |
| First technical slice | New installation, initial administrator and safe login. Another account cannot read restricted objects. |
| First classroom | A teacher can lead 6A and 7B while teaching Maths in 8A. Only the authorized tasks appear in each context. |
| First complete school flow | A teacher changes a mark in both directions, submits and requests correction. Admin rejects once, then approves a new request. Guardian, report and dashboard agree after republication. |
| Commercial pilot | Test all 17 retained modules in [the register](../START-HERE.md). Import a rehearsal dataset, reconcile balances, prove recovery and obtain a real school decision. |

## Scope changes

| Deferred ID | Decision | Remaining boundary |
| --- | --- | --- |
| M10 | Expense management | M09 reconciles collections and refunds. Inventory owns purchase receipts. No general cash book or profit-and-loss report. |
| M13 | Certificate management | Academic report cards remain. |
| M14 | ID card management | Student and employee database identifiers remain. |
| M16 | Library management | Books may be held as inventory. No circulation or overdue fines. |
| M19 | Visitor management | No visitor register, passes or pickup module. |

There is no student login, student photo, homework attachment, student homework upload or payroll. Parent accounts act only through verified links. Homework is text-only with one evening digest. Treat the proposed seven-day start time and completion policy as review points. No native app, payment gateway, live GPS, physical printing or live chat in this build.

## Commercial inputs to validate

Working offer from prior planning — ₹45,000 setup and ₹10 per active learner per month. If all are billable, the range is ₹1,000–₹15,000 monthly before costs. These are planning figures. Get agreement on the monthly snapshot, minimum charge, billing in advance, grace period and export on exit. Free customization for this school still needs a recorded change, impact, tests and sign-off.

Use a monthly cost sheet with the actual VPS invoice, region charges, independent backup storage and recovery traffic, domain, WhatsApp usage, monitoring, support hours and taxes. Keep school fee collections completely separate from the school's ERP subscription. Confirm who pays each provider and who authorizes overages. No paid integration becomes active from a planning assumption.

## Responsibility

The solo developer owns implementation, evidence and maintenance. The principal or delegated school owner confirms academic rules, access and acceptance. An authorized finance representative validates balances independently. Support requires time-limited approval. Use synthetic role accounts to test separation. A simulated approver cannot sign a real release.
