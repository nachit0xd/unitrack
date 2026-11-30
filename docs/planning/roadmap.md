# UniTrack — Development Roadmap

## Document Information

| Field | Value |
|---|---|
| Project | UniTrack |
| Version | 1.0 |
| Status | Approved implementation roadmap |
| Project Phase | Phase 0 - Planning and Design |
| Delivery Model | Incremental solo development |

## 1. Purpose and scope

This roadmap translates the approved requirements, business rules, use cases, database, architecture, REST contract and UI specifications into an implementation sequence. Phase 0 is still open until the backlog, milestones, workflow and final review are completed. No application implementation is implied by this document.

The project remains a modular monolith with React/TypeScript, FastAPI, PostgreSQL, Docker Compose and GitHub Actions. The Spanish interface and English technical records are preserved. The MVP covers mandatory requirements; Should and Could work is conditional on remaining capacity and shall not displace core acceptance. No new feature scope is introduced.

## 2. Development strategy

Use incremental and iterative development with a lightweight Kanban board. Keep one primary implementation issue in progress, use short-lived branches, self-reviewed pull requests and automated checks. Integrate small verified changes into main. Test and document each increment; Phase 6 is an integration gate, not the first testing activity. Stable task identifiers are planning references, not GitHub issue numbers. The final workflow, labels, issue templates and Definition of Done will be ratified in Day 7 part two.

## 3. Phase roadmap and milestones

| Phase | Milestone | Goal | Mandatory hours | All planned hours |
|---|---|---|---:|---:|
| PH-00 — Planning and Design | MS-00 | Approved design, backlog and development workflow | Already planned; remaining closeout excluded | — |
| PH-01 — Development Environment Setup | MS-01 | Reproducible local environment and automated baseline checks. | 17–28 | 17–28 |
| PH-02 — Database Implementation | MS-02 | Versioned PostgreSQL schema and integrity verification. | 18–28 | 18–28 |
| PH-03 — Backend Foundation and Authentication | MS-03 | Secure authenticated API foundation. | 26–41 | 28–44 |
| PH-04 — Academic Management API | MS-04 | Academic CRUD, authoritative calculations and calendar/dashboard APIs. | 40–63 | 49–77 |
| PH-05 — Frontend Development | MS-05 | Responsive Spanish interface integrated with the approved REST API. | 38–61 | 46–75 |
| PH-06 — Integration and Testing | MS-06 | Verified end-to-end core MVP and documented quality evidence. | 24–40 | 24–40 |
| PH-07 — Documentation and Deployment | MS-07 | Reproducible portfolio release, with public deployment conditional on readiness. | 15–25 | 18–31 |

Milestone completion depends on mandatory acceptance, not on a calendar deadline. The phase sequence is PH-00 → PH-01 → PH-02 → PH-03 → PH-04 → PH-05 → PH-06 → PH-07. Foundation work in PH-05 may begin once its specific dependencies are satisfied, but a solo developer should limit work in progress. Optional issues are excluded from mandatory milestone gates; if selected they must pass their own tests and may not leave partially exposed functionality.

## 4. Work breakdown structure

Priority: M = mandatory delivery work; S = optional Should work; C = optional Could work. These task priorities reflect delivery needs and do not change the approved FR/NFR priorities. Estimates are focused engineering hours including task-level tests and documentation. Dependencies are finish-to-start unless explicitly stated. TASK-101 and TASK-102 require MS-00 closure.

### 4.1. PH-01 — Development Environment Setup

| Task | Title | Priority | Hours | Dependencies | Acceptance evidence |
|---|---|---|---:|---|---|
| TASK-101 | Initialize backend and Python tooling | M | 3–5 | — | FastAPI health endpoint; dependency lock/version policy; Ruff and pytest run. |
| TASK-102 | Initialize frontend and TypeScript tooling | M | 3–5 | — | Vite/React app builds; router, lint and test baseline configured. |
| TASK-103 | Configure PostgreSQL and Docker Compose | M | 4–6 | TASK-101, TASK-102 | Services start from clean checkout; private DB network, health checks and persistent volume. |
| TASK-104 | Configure environment and secret handling | M | 2–4 | TASK-103 | Validated settings and .env.example; local same-origin proxy; no committed secrets. |
| TASK-105 | Establish CI quality checks | M | 3–5 | TASK-101, TASK-102, TASK-103, TASK-104 | GitHub Actions runs backend/frontend checks and PostgreSQL test service. |
| TASK-106 | Verify reproducible developer setup | M | 2–3 | TASK-104, TASK-105 | Fresh setup instructions and smoke checks pass. |

### 4.2. PH-02 — Database Implementation

| Task | Title | Priority | Hours | Dependencies | Acceptance evidence |
|---|---|---|---:|---|---|
| TASK-201 | Configure SQLAlchemy and Alembic | M | 3–5 | TASK-106 | Engine, session factory, ORM base and migration configuration. |
| TASK-202 | Implement academic schema migration | M | 5–8 | TASK-201 | Five academic tables, constraints, indexes and timestamp triggers match reference. |
| TASK-203 | Implement session persistence migration | M | 3–4 | TASK-202 | user_sessions schema and indexes; upgrade/downgrade verified. |
| TASK-204 | Set up database roles and test fixtures | M | 3–5 | TASK-203 | Separate app/migrator roles and isolated synthetic fixtures; no production credentials. |
| TASK-205 | Verify schema integrity and migration lifecycle | M | 4–6 | TASK-204 | PostgreSQL tests for constraints, cascades and active uniqueness; upgrade/downgrade/rebuild checks. |

### 4.3. PH-03 — Backend Foundation and Authentication

| Task | Title | Priority | Hours | Dependencies | Acceptance evidence |
|---|---|---|---:|---|---|
| TASK-301 | Build API foundation and error handling | M | 4–6 | TASK-205 | Versioned router, settings, Problem Details, request IDs, safe logs and service-owned transactions. |
| TASK-302 | Implement registration and password security | M | 4–6 | TASK-301 | API-001; normalized unique email, Argon2id, validation and duplicate handling. |
| TASK-303 | Implement login and opaque sessions | M | 5–8 | TASK-302 | API-002; token hash storage, expiry, idle timeout and cookie after commit. |
| TASK-304 | Implement session recovery and logout | M | 4–6 | TASK-303 | API-003/004; touch policy, revocation, cookie clearing and retention maintenance. |
| TASK-305 | Implement request security and ownership foundation | M | 4–7 | TASK-303, TASK-304 | CSRF, Origin, rate limiting, generic resource access errors and ownership helpers. |
| TASK-306 | Implement optional profile API | S | 2–3 | TASK-305 | API-005/006; only display name editable. |
| TASK-307 | Verify authentication and security gate | M | 5–8 | TASK-305 | Core API-001–004 tests, expiry/revocation, invalid requests and isolation; optional profile tests if implemented. |

### 4.4. PH-04 — Academic Management API

| Task | Title | Priority | Hours | Dependencies | Acceptance evidence |
|---|---|---|---:|---|---|
| TASK-401 | Implement deletion preview and transaction foundation | M | 4–6 | TASK-307 | Shared preview fingerprint/If-Match handling, ownership and lock hierarchy; no locks during confirmation. |
| TASK-402 | Implement academic periods | M | 5–8 | TASK-401 | API-007–012/034; activation atomic, deletion preview and cascades; historical access. |
| TASK-403 | Implement courses | M | 4–7 | TASK-402 | API-013–017/035; base course detail; defaults and deletion; complete performance integration in TASK-406. |
| TASK-404 | Implement assessments and grade management | M | 6–9 | TASK-403 | API-019–023/036; positive weights, concurrent sum checks, grade/temporal validation and conditional deletion. |
| TASK-405 | Implement academic calculation domain | M | 5–8 | TASK-403 | Pure decimal formulas, null semantics, required grade, status/feasibility and boundary tests; calculation coverage >=80%. |
| TASK-406 | Expose performance API and course detail integration | M | 3–5 | TASK-404, TASK-405 | API-024/025 and completed API-015; consistent snapshot and authoritative precision. |
| TASK-407 | Implement calendar and upcoming assessments | M | 4–6 | TASK-404 | API-026/027; date-only/timed handling, no duplicates, timezone and chronological ordering. |
| TASK-408 | Implement academic dashboard | M | 4–6 | TASK-406, TASK-407 | API-033; active-period counts, performance and limited lists; empty context. |
| TASK-409 | Implement optional grading configuration | S | 3–5 | TASK-404, TASK-405 | API-018; reject incompatible scale changes; transactional tests. |
| TASK-410 | Implement optional custom events | S | 4–6 | TASK-407, TASK-401 | API-028–032/037; modality, month overlap, ownership and deletion. |
| TASK-411 | Implement optional credits and colors | C | 2–3 | TASK-403 | FR-019/020; bounded credits and hex colors in course API. |
| TASK-412 | Verify academic API contract and concurrency | M | 5–8 | TASK-408 | All 24 mandatory academic operations tested against contract; independent concurrent connections; optional capabilities tested if selected. |

### 4.5. PH-05 — Frontend Development

| Task | Title | Priority | Hours | Dependencies | Acceptance evidence |
|---|---|---|---:|---|---|
| TASK-501 | Implement UI foundations and API client | M | 5–8 | TASK-106, TASK-301 | CSS tokens, shared controls, routing, fetch, TanStack Query, errors and test helpers. |
| TASK-502 | Implement public pages and authentication flow | M | 5–8 | TASK-501, TASK-307 | UI-001–003/010; session recovery, protected routes, logout and private cache isolation. |
| TASK-503 | Implement protected layout and active context | M | 4–6 | TASK-502, TASK-402 | Sidebar/topbar, responsive navigation, period selector and breadcrumb context. |
| TASK-504 | Implement period and course interfaces | M | 5–8 | TASK-503, TASK-403 | UI-005/006; CRUD, pagination, confirmation previews and contextual navigation. |
| TASK-505 | Implement course detail and assessment dialogs | M | 7–11 | TASK-504, TASK-406 | UI-007; evaluation CRUD, grade and schedule dialogs, authoritative performance and required grades. |
| TASK-506 | Implement calendar interface | M | 4–7 | TASK-503, TASK-407 | UI-008; month and agenda, scheduling, date-only semantics and upcoming assessments. |
| TASK-507 | Implement academic dashboard | M | 4–6 | TASK-503, TASK-408 | UI-004; summary metrics, per-course indicators and empty states. |
| TASK-508 | Implement optional profile interface | S | 2–3 | TASK-502, TASK-306 | UI-009; read-only email and editable display name. |
| TASK-509 | Implement optional grading configuration UI | S | 2–3 | TASK-505, TASK-409 | DLG-003 and optional scale creation fields; conflict feedback. |
| TASK-510 | Implement optional custom events UI | S | 3–5 | TASK-506, TASK-410 | DLG-007 and event actions, preview/delete and agenda integration. |
| TASK-511 | Implement optional credits and colors UI | C | 1–3 | TASK-504, TASK-411 | Conditional controls and accessible color identifiers. |
| TASK-512 | Verify responsive layouts and component states | M | 4–7 | TASK-505, TASK-506, TASK-507 | UI-TC scenarios, keyboard, mobile scroll, states and error handling; optional UI tests if enabled. |

### 4.6. PH-06 — Integration and Testing

| Task | Title | Priority | Hours | Dependencies | Acceptance evidence |
|---|---|---|---:|---|---|
| TASK-601 | Establish full-stack integration test environment | M | 3–5 | TASK-412, TASK-512 | Reproducible PostgreSQL-backed integration setup and synthetic test data. |
| TASK-602 | Verify critical user journeys and traceability | M | 5–8 | TASK-601 | Registration/login, period activation, CRUD, grades, calendar, dashboard and logout; FR/UC/API evidence. |
| TASK-603 | Verify security and concurrency end to end | M | 4–7 | TASK-601 | Cross-user rejection, CSRF, concurrent weights/activation, deletion reconfirmation and session expiry. |
| TASK-604 | Verify accessibility and browser compatibility | M | 4–7 | TASK-602 | Keyboard, focus, contrast and responsive checks; distinguish mandatory and Should browser targets. |
| TASK-605 | Measure performance and resolve defects | M | 5–8 | TASK-602, TASK-603, TASK-604 | Record NFR-011/012 Should benchmarks when feasible; fix blocking defects and rerun tests. |
| TASK-606 | Complete MVP release candidate review | M | 3–5 | TASK-605 | Must acceptance evidence, optional feature inventory, known limitations and clean CI. |

### 4.7. PH-07 — Documentation and Deployment

| Task | Title | Priority | Hours | Dependencies | Acceptance evidence |
|---|---|---|---:|---|---|
| TASK-701 | Complete developer and user documentation | M | 4–6 | TASK-606 | README setup, architecture links, API usage, testing instructions, limitations and synthetic demo. |
| TASK-702 | Build production deployment configuration | M | 4–7 | TASK-606 | Nginx, same-origin HTTPS design, production containers, migrations, least privilege and secure settings. |
| TASK-703 | Verify release deployment and data lifecycle | M | 4–7 | TASK-702 | Production-like local smoke test, backup/restore, session cleanup and release readiness checklist. |
| TASK-704 | Evaluate and perform public deployment | S | 3–6 | TASK-703 | Select host only after readiness; HTTPS, coordinated rate limits, secrets, recovery strategy and cost verified; otherwise local demo. |
| TASK-705 | Publish portfolio release | M | 3–5 | TASK-701, TASK-703 | Version tag, release notes, screenshots/demo and evidence; hosted URL only if safely deployed. |

## 5. Dependency and integration policy

The main delivery chain is environment → migrations → secure authentication → academic transactions → calculations/API → UI integration → full-stack verification → release. TASK-403 initially delivers course resource behavior; TASK-406 completes the performance-bearing course detail contract before the academic milestone. TASK-405 can be implemented independently of assessment persistence after course design is established, but API integration needs TASK-404. Optional frontend work depends on the corresponding optional API work. When optional work is selected, finish and verify it before the release candidate; otherwise defer it explicitly and hide the feature. Mandatory validation and ownership requirements are not optional even if an associated optional feature is deferred.

The estimated ranges are not a calculated critical path or promised calendar dates; task execution is primarily sequential for a solo developer. At each milestone review actual effort, blockers and revised estimates.

## 6. Milestone acceptance gates

| Milestone | Exit criteria |
|---|---|
| MS-00 | All Phase 0 design artifacts approved; roadmap, issue backlog, milestones, workflow and final review completed. |
| MS-01 | Clean checkout runs reproducible services and CI baseline; setup documented. |
| MS-02 | PostgreSQL migrations, schema constraints, role separation and fixtures verified. |
| MS-03 | Mandatory auth/session/security operations pass; private ownership foundation established. |
| MS-04 | All 28 mandatory REST operations across authentication and academic modules available and tested; core calculations, concurrency and contract checks pass. |
| MS-05 | Mandatory UI journeys integrated with real API; responsive behavior, forms and error states implemented and tested. |
| MS-06 | Core functional/security/integration acceptance evidence and clean CI; no known release-blocking defects. |
| MS-07 | Reproducible release, documentation, synthetic demo and production-like smoke checks; public deployment only if readiness conditions are met. |

## 7. Effort and schedule

| Scope | Tasks | Engineering hours |
|---|---:|---:|
| Mandatory | 44 | 178–286 |
| Should | 7 | 19–31 |
| Could | 2 | 3–6 |
| Total planned | 53 | 200–323 |

Add a 20% planning contingency for rework, learning, integration surprises and interruptions, not as a separate feature budget. Mandatory envelope: 214–344 hours. Full planned envelope: 240–388 hours.

| Focused hours/week | Mandatory weeks (rounded up, contingency included) | Full planned weeks |
|---:|---:|---:|
| 10 | 22–35 | 24–39 |
| 15 | 15–23 | 16–26 |
| 20 | 11–18 | 12–20 |
| 25 | 9–14 | 10–16 |

These scenarios do not assume a confirmed weekly availability. An earlier illustrative eight-week schedule is not a commitment; revise it using actual throughput. No due dates or hosting budget are assigned in this first-half plan.

## 8. Risk register

| ID | Risk | Likelihood / impact | Mitigation and response |
|---|---|---|---|
| RSK-001 | Scope growth | High / High | Freeze mandatory scope; defer optional work until core gates pass. |
| RSK-002 | Underestimated learning effort | High / Medium | Small tasks, timebox investigation, re-estimate at milestones. |
| RSK-003 | Concurrent academic mutations | Medium / High | Implement lock order, real PostgreSQL tests, independent connections. |
| RSK-004 | Session or ownership flaws | Medium / High | Security tests in PH-03 and PH-06; no public exposure before readiness. |
| RSK-005 | API/frontend divergence | Medium / High | Compare generated OpenAPI with reference, test contract and integration early. |
| RSK-006 | Decimal or timezone errors | Medium / High | Pure decimal tests, offset-aware timestamps, date-only and DST boundary tests. |
| RSK-007 | Environment or migration drift | Medium / High | Version dependencies, Compose, Alembic and CI from clean checkout. |
| RSK-008 | UI accessibility or responsive defects | Medium / Medium | Shared components, 360/768/1440 checks, manual keyboard and focus tests. |
| RSK-009 | Hosting cost or operational readiness | Medium / High | Evaluate later; local reproducible demo is fallback; no insecure public release. |
| RSK-010 | Loss of progress or documentation drift | Medium / Medium | Frequent small commits, PR review, linked evidence and periodic backups. |

## 9. Scope and traceability

The 40 functional requirements, 22 non-functional requirements, 40 business rules, 34 use cases, 37 REST operations, 10 UI pages and 10 dialogs remain authoritative in their respective documents. API-001–004 are mandatory auth, API-005/006 optional profile, API-007–027 and API-033–036 academic operations with API-018 optional grading, and API-028–032/037 optional events. The 28 mandatory and nine Should API operations are preserved. Credits and color are optional attributes, not new endpoints. The task catalog covers implementation responsibilities; detailed per-issue FR/UC/BR/NFR/API/UI references will be attached in Day 7 part two. Tests inherit the existing DB-TC, ARC-TC, API-TC and UI-TC scenarios.

## 10. Change control and progress measurement

Use stable task IDs and record scope, dependency, estimate and acceptance changes. Track actual hours and completed mandatory acceptance evidence separately from optional work. A phase is complete when its gate passes, not simply when the issue count reaches zero. Reopen failed acceptance checks. Do not treat a design artifact or a GitHub issue as a working feature.

## 11. Related documentation

- [Project overview](project-overview.md)
- [Requirements](requirements.md)
- [Business rules](business-rules.md)
- [Use cases](../design/use-cases.md)
- [Database design](../design/database-design.md)
- [Architecture](../design/architecture.md)
- [REST API design](../design/api-design.md)
- [OpenAPI reference](../design/openapi.yaml)
- [UI design](../design/ui-design.md)
- [Design system](../design/design-system.md)
- [Wireframes](../wireframes/README.md)

## 12. Status

The approved roadmap defines the delivery priorities and preliminary estimates. The implementation tasks are tracked in the [issue backlog](https://github.com/nachit0xd/unitrack/issues) and the [development board](https://github.com/users/nachit0xd/projects/1). The [Phase 0 review](phase-0-review.md) records the remaining acceptance checks for MS-00. Implementation has not started.
