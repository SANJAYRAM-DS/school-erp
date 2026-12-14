# Phase 01 · Design the first working slice

## 1. Outcome and status

Design gate complete. This document specifies the synthetic first-admin setup, sign-in, suspended access and no-permission state required by the [roadmap](../../ROADMAP.md). Phase 03 retains ownership of every feature workflow. [M21](../modules/M21.md) and [shared architecture](../03-architecture.md) supply the rule and contract baseline.

## 2. Before → After

| Starting point | Design outcome | Affected actor |
| --- | --- | --- |
| Provisioning requires a first administrator | A private operator starts one resumable operation. The invited administrator activates the reserved account | ATG operator, school administrator |
| Session and grants defined at module level | Signed out, signed in, suspended and forbidden have observable response and screen states | School administrator, teacher |
| One school and isolated metadata | Writes have a named authority and recovery boundary | Operator and school users |

## 3. Files to open

1. [M21](../modules/M21.md) · Rules and requirements, then Service contracts and acceptance.
2. [This design](phase-01.md#4-how-it-works) · Acceptance examples, UI, API and data boundaries.
3. [Verification](../04-verification.md) · Turn a flow into tests.
4. [Progress](../05-progress.md) · Non-feature gates and Phase 03 queue.

## 4. How it works

### Actors and fixture

Use one synthetic installation `demo-school` at `school.erp.test`, with a separate control database and school database. The ATG operator is pre-authorized for that installation in the private operations boundary. School accounts cannot call provisioning. The reserved invite is for the synthetic school administrator `demo-admin`. A separately seeded active teacher `demo-teacher` has a valid password and zero role-management grants. The suspended-account case starts with `demo-admin` active in two independent browser sessions. A separate authorized fixture actor applies suspension under the M21 delegation rules. Production operator assignment, recipient verification, invitation delivery, suspension authority and MFA policy require confirmation before affected real use. Synthetic activation uses a captured invitation and fake delivery.

### Acceptance examples

| Case and trace | Given and action | Expected observable result |
| --- | --- | --- |
| Setup permitted · REQ-M21-01 · BR-M21-09/13/14 · TC-M21-01-A | Authorized operator submits `demo-school`, target schema and reserved invite reference through the private boundary | 202 identifies one operation. It reaches ready only after school schema and invite exist. Invite redemption creates a password hash, activates the reserved admin once and leads to sign-in |
| Setup denial · REQ-M21-01 · BR-M21-09/13/14 · TC-M21-01-B | Send the same request on an unrecognized host, or call the private operation with a school session | Unknown host receives an edge rejection before school lookup. School session has no operator authorization. No job, DB or invite is created |
| Setup replay and recovery · REQ-M21-01 · BR-M21-09/13/14 · TC-M21-01-A | Two operator requests with the same key and body overlap, or the process stops after the school-side commit and before the control checkpoint | One operation and invite. A retry verifies and reuses school-side state before advancing. Same key with changed body returns 409. A different key cannot reserve another first invite |
| Activation boundary · REQ-M21-01/02 · BR-M21-02/06/09 · TC-M21-01-A and TC-M21-02-A extensions | Redeem at the expiry instant, resend after success, or redeem simultaneously in two sessions | At expiry the token is invalid. Only one redemption can activate or set the password. A repeat presents a neutral invalid/used message and a sign-in link |
| Sign-in permitted · REQ-M21-02 · BR-M21-01/02/04/05 · TC-M21-02-A extension | Active admin submits their username and correct synthetic password | 200 and a rotated session cookie. The session read returns the admin reference, expiry and permitted capabilities. The browser enters the signed-in home |
| Suspended and reversed · REQ-M21-02 · BR-M21-04/05/12 · TC-M21-02-A/B | Suspend the active admin, request the signed-in session in both browsers, then reactivate and retry using an old cookie | Both sessions lose access on their next request. A suspended login gives the same response as invalid credentials. Reactivation leaves old cookies invalid and requires fresh sign-in |
| Permission denied · REQ-M21-03 · BR-M21-09/10/11/12 · TC-M21-03-B extension | Active teacher signs in successfully, then submits a well-formed grants request with a fixture role UUID and valid CSRF token | 403 with a generic forbidden response. The teacher remains signed in. Grant state, policy version and successful-change audit are unchanged. Denial is recorded safely |
| Session failure boundaries · REQ-M21-02 · BR-M21-04/05/06/07/08 · TC-M21-02-A/B | Sign out then replay the cookie. Repeat at the idle expiry instant. Retry invalid credentials past the configured throttle. Replay an already consumed recovery token | Old sessions fail, exactly-at-expiry fails, throttling returns 429, and recovery cannot change the password twice. Login alerts use the fake adapter and omit credentials |

### Screen states and wireframes

```text
Desktop                                  Narrow mobile
+--------------------------------------+ +-----------------------+
| School ERP                  EN / தமிழ் | | School ERP  EN / தமிழ் |
|          Sign in                     | | Sign in               |
|          Username or mobile          | | Username or mobile    |
|          [____________________]      | | [___________________] |
|          Password [___________]      | | Password              |
|          [Sign in]                   | | [___________________] |
|          Recover access              | | [Sign in]             |
|          [Status message]            | | Recover access        |
+--------------------------------------+ | [Status message]      |
                                         +-----------------------+
```

The invite screen reuses the form layout with New password, Confirm password and Activate account. Its expired or used state offers Sign in and a neutral recovery path. The private operator view contains installation reference, schema target, operation status and Retry only for recoverable failure. Status values are queued, running, ready and needs attention. It carries no credential or invitation token.

| State | English / Tamil example | Behaviour |
| --- | --- | --- |
| Sign-in ready | Sign in / உள்நுழைக | Label fields, allow keyboard submission and password manager autofill |
| Pending | Signing in… / உள்நுழைகிறது… | Keep one submission in flight and announce progress |
| Invalid or suspended | Unable to sign in / உள்நுழைய முடியவில்லை | Generic response. Clear password and preserve editable identifier locally |
| Session ended | Sign in again / மீண்டும் உள்நுழைக | Clear private client state and return to sign-in |
| Forbidden | You do not have permission / உங்களுக்கு அனுமதி இல்லை | Stay signed in. Display heading and Back to home link. Suppress protected payload |
| Network or temporary failure | Try again / மீண்டும் முயலவும் | Announce failure and allow deliberate retry. Refresh authoritative provisioning status before retrying |

Focus follows visible order and moves to the denial heading on navigation. Text and status can wrap on narrow screens. The authorized home can display a neutral empty state before school data exists.

### Proposed API contract

Use same-origin HTTPS, secure HttpOnly session cookies and CSRF protection for unsafe browser requests including login and logout. API paths are relative to `/api/v1`. Reference values are opaque UUIDs. Times are UTC ISO 8601. The common error envelope has required `code`, `messageKey` and `requestId`, with optional safe `fieldErrors`. Example forbidden response is `{"code":"forbidden","messageKey":"access.forbidden","requestId":"demo-request-1"}`.

| Operation | Request and authority | Success and relevant failure |
| --- | --- | --- |
| `POST /operations/provision` | Private operator only. Required `installationRef`, `schemaTarget`, `adminInviteRef` and `Idempotency-Key`. Resolve installation from trusted deployment configuration and operator grant | 202 with `jobId,state,schemaVersion`. Schema version may be null before initialization. 409 on conflicting input or reservation, 503 when temporarily unavailable |
| `GET /operations/provision/{jobId}` | Same operator and installation check | 200 with same status fields. 404 when the job is outside scope |
| `POST /accounts/activate` | Required one-time `token,password` through same-origin activation flow. Confirm password is local UI validation | 200 with `state: active`. Invalid, used or expired token receives a neutral 400. Password and token stay out of responses, URLs and logs. Sign-in follows activation |
| `POST /session` | Required `usernameOrVerifiedMobile,password`. Only verified mobile aliases are eligible | 200 with `accountRef,sessionExpiry,capabilities` and rotated cookie. Generic 401 for unknown, wrong or suspended credentials, 400 for malformed input, 429 for throttling |
| `GET /session` and `DELETE /session` | Read the current server session. Delete with CSRF and revoke it server-side | 200 with session summary for GET, 204 for successful or already-completed sign-out subject to CSRF. Protected read with revoked or missing session returns 401 |
| `PUT /roles/{id}/grants` | Existing M21 route. Required `permissions,scope,version`. Recheck delegation and expected version server-side | 200 with `policyVersion,affectedCount` for authorized update. Test fixture teacher receives 403 before role lookup. Authorized actor with obsolete version receives 409 |

401/403 behavior is a proposed contract to verify with the selected DRF handler. CSRF failures use 403 with their own safe code. No client-supplied capability can authorize an action.

### Authoritative state and recovery

| Data boundary | Minimal authority and constraints |
| --- | --- |
| Control DB | Holds installation binding and provisioning operation only. Unique installation reference, expected host and first-admin reservation, and unique operation key per actor, action and installation. Store a request fingerprint and result reference. Secrets are referenced through approved configuration |
| School DB | Owns reserved account, unique normalized login identifiers, invitation token digest and expiry/consumed timestamp, password hash, account state, session epoch, device sessions, scoped grants and audit. Mobile login lookup requires a unique verified alias. Raw invitation and login credentials stay out of control records |
| Browser | Keeps only current session-derived display state. Capabilities drive navigation. Refresh on new session and clear private queries when access ends or the user changes |

Provisioning records intent in a short control transaction and uses a per-installation claim to serialize workers. Checkpoint the database binding, verified schema and reserved invite. Each school-side stage uses stable references and uniqueness so it can safely repeat after a crash. Validate existing ownership before reuse. A conflicting database binding or unknown result requiring operator diagnosis stops the operation at needs attention. There is no transaction across the two databases.

Activation locks the invite and reserved account in one school transaction, checks expiry and consumption, stores the password hash, activates the account, consumes the invite and writes audit. Failure leaves the invite and account in their preceding state. Suspension changes state and increments the session epoch in one audited transaction. Requests compare the session epoch and idle cutoff against server state. At the cutoff the session has expired. Reactivation leaves the incremented epoch in place. Privileged writes recheck current state and permission within their school transaction. Failed authorization preserves domain records, successful-change history and report state.

Phase 03 proposes the minimum control and school migrations in dependency order, with blank-database and repeated setup checks. Keep schema changes additive for rollback-compatible releases. If initialization fails before readiness, leave the operation recoverable and school access closed. Where school writes already exist, preserve committed state and prefer compatible rollback or forward repair; validate restore only in isolation. Relevant downstream readers are the session endpoint, role navigation, private operation status, restricted audit and protected reports. Rosters, attendance, fees, exam results and outbound school messages remain outside this slice.

## 5. Why this approach

Database transactions make changes inside one database atomic. Here a checkpointed operation plus stable identifiers lets setup resume across two databases. One synchronous request is a viable interface, but it still needs durable checkpoints because a timeout can occur after a school-side commit. The chosen job-style contract preserves observable progress and prevents lost responses from creating duplicate first admins. This is a reversible engineering choice. The real invitation channel, token lifetime, delegation policy and Q233 MFA risk decision remain open. The design uses a fixture-specified expiry to test its boundary without setting school policy.

## 6. Proof and gaps

| Check | Expected | Actual | Result |
| --- | --- | --- | --- |
| Walk the allowed login, suspended next request and well-formed teacher denial through examples, response states and authoritative data | Each case gives a fixture, action and observable result | 200 active sign-in, rejected revoked session and 403 teacher denial trace to existing M21 requirements and rules | PASS · design |
| PowerShell `Test-Path` for relative Markdown links, `Select-String` for workflow rows, and `git diff --check` | Reachable design and progress records, 70 workflows still Planned, docs-only changes | 91 local file links resolved across four documents. All 70 rows remained Planned. Whitespace checks passed for tracked changes and the new note | PASS · documentation |
| Runtime authorization, concurrency, migration, rollback and downstream smoke | Executable proof in owning phases | No runtime evidence produced | NOT RUN |

## 7. Try it yourself

Run `Set-Location E:\erp\docs`, then `Select-String -Path docs/learning/phase-01.md -Pattern '^\| (Sign-in permitted|Permission denied|Suspended and reversed)'`. Expect three acceptance rows. Predict which response leaves the user signed in after a failed action.

## 8. Checkpoint

[Current checkpoint](CURRENT.md) lists unresolved real-use approvals. Phase 02 builds the deployable foundation after `NEXT 02`.
