# School ERP · Start here

**One customized school · 17 modules · 70 workflows · 35 Markdown files**

Ippo first priority M21-la one school setup and safe login. Adhukku munnaadi oru small working app, database connection, test pipeline and staging path ready pannuvom. Attendance-ku varumbodhu teacher, admin, parent moonu views-um serthu verify pannuvom.

## First session in VS Code

1. ZIP extract panni indha file irukkura ERP folder-ai open pannu. Old 22-module folder mela overwrite panna vendam.
2. Read [scope](docs/01-scope.md) and [first five sessions](ROADMAP.md). Check [the decisions marked Review](docs/02-rules.md) only when the relevant work starts.
3. Fresh folder-na [README](README.md) commands use panni planning baseline commit pannu. App code innum create pannala.
4. [Progress](docs/05-progress.md) la first row M21-01. Foundation ready aana andha row mattum active pannu. Reference-ku [attendance example](docs/examples/attendance.md) paaru.

## Module register

| Spec | Area | Phases | Flows |
| --- | --- | --- | --- |
| [M01](docs/modules/M01.md) | Admission | 06 | 4 |
| [M02](docs/modules/M02.md) | Student records | 04, 06, 14 | 6 |
| [M03](docs/modules/M03.md) | Teacher and staff | 04, 09 | 5 |
| [M04](docs/modules/M04.md) | Academic setup | 04, 09, 14 | 4 |
| [M05](docs/modules/M05.md) | Attendance | 05, 07 | 8 |
| [M06](docs/modules/M06.md) | Homework | 07 | 3 |
| [M07](docs/modules/M07.md) | Examinations | 10 | 3 |
| [M08](docs/modules/M08.md) | Report cards and performance | 10 | 2 |
| [M09](docs/modules/M09.md) | Fee management | 08 | 5 |
| [M11](docs/modules/M11.md) | Timetable | 09 | 2 |
| [M12](docs/modules/M12.md) | Parent communication | 07 | 3 |
| [M15](docs/modules/M15.md) | Leave | 09 | 1 |
| [M17](docs/modules/M17.md) | Inventory | 12 | 2 |
| [M18](docs/modules/M18.md) | Transport | 13 | 2 |
| [M20](docs/modules/M20.md) | Management dashboard | 04, 05, 07, 08, 09, 10, 14 | 7 |
| [M21](docs/modules/M21.md) | Security and administration | 03, 04, 06, 14 | 7 |
| [M22](docs/modules/M22.md) | Reports and exports | 03, 04, 05, 08, 10, 14 | 6 |

## Where things live

- **25 core files** — [README](README.md), [scope](docs/01-scope.md), [rules](docs/02-rules.md), [architecture](docs/03-architecture.md), [verification](docs/04-verification.md), [progress](docs/05-progress.md), 17 specifications above, [runbook](docs/ops/01-runbook.md) and [onboarding](docs/ops/02-school-onboarding.md).
- **7 reusable templates** — [decision](docs/templates/decision.md), [workflow](docs/templates/flow.md), [defect](docs/templates/defect.md), [review](docs/templates/review.md), [incident](docs/templates/incident.md), [training](docs/templates/training.md), [release](docs/releases/TEMPLATE.md).
- **3 references** — this guide, [roadmap](ROADMAP.md) and [worked attendance flow](docs/examples/attendance.md).

Use a copy of a template only when it adds information. Start a new AI chat with the current scope, one progress row and its linked module. Never send real school records, passwords or backups to a chat.
