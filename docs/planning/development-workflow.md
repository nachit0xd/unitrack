# UniTrack — Development Workflow

## Document Information

| Field | Value |
|---|---|
| Project | UniTrack |
| Version | 1.0 |
| Phase | Phase 0 - Planning and Design |
| Development Model | Incremental solo development |
| Management Method | Lightweight Kanban |

## 1. Purpose

This document establishes the development, verification and integration workflow of UniTrack. The approved roadmap and technical specifications remain authoritative for project scope.

## 2. Project Management

GitHub Issues represent individual development tasks. GitHub Projects provides visual progress tracking, and milestones represent phase-level acceptance gates.

Stable `TASK-NNN` identifiers shall be preserved independently of GitHub issue numbers. The [development backlog](https://github.com/nachit0xd/unitrack/issues) and [project milestones](https://github.com/nachit0xd/unitrack/milestones) complement the [roadmap](roadmap.md).

The [UniTrack — Development Board](https://github.com/users/nachit0xd/projects/1) is linked to `nachit0xd/unitrack`. The board uses Status and Milestone alongside the issue fields Priority, Phase, Estimate min, Estimate max and Actual effort. Effort is expressed in focused engineering hours. Use Development Board for status, Full Backlog for the task list, Current Phase for the active phase, and Must Scope for mandatory work. When a phase starts, update the Current Phase filter to the corresponding `phase: N` label.

## 3. Workflow Statuses

| Status | Meaning |
|---|---|
| Backlog | Planned work not yet ready for implementation. |
| Ready | Dependencies and readiness criteria satisfied. |
| In Progress | Active implementation. |
| In Review | Implementation awaiting verification or integration. |
| Done | Acceptance criteria satisfied and changes integrated. |

The developer should maintain one primary task in progress at a time. Blocked work shall identify its impediment explicitly and use the `blocked` label without inventing an additional workflow status. Move work back to an appropriate state if acceptance fails. Keep issue state and board status consistent; Ready does not mean the issue is closed.

After MS-00 closure, TASK-101 and TASK-102 are Ready; the remaining 51 implementation tasks begin in Backlog. Subsequent tasks become Ready when their dependencies and readiness criteria are met.

## 4. Prioritization

Tasks use Must, Should and Could priorities. Mandatory scope takes precedence over optional work. Optional functionality shall not be exposed before its implementation and verification are complete. Deferred optional tasks may be reassigned to future milestones without altering mandatory release criteria.

Use labels for priority (`priority: must`, `priority: should`, `priority: could`), phase (`phase: 0` through `phase: 7`), area (`area: backend`, `area: frontend`, `area: database`, `area: infrastructure`, `area: security`, `area: testing`, `area: documentation`), and type (`type: feature`, `type: setup`, `type: improvement`, `type: bug`, `type: test`, `type: docs`). The `blocked` label identifies impediments. These labels classify work; the approved requirement priorities remain authoritative.

## 5. Definition of Ready

A task is ready when:

- Its objective and scope are clear.
- Acceptance criteria are defined and verifiable.
- Required dependencies are satisfied.
- Relevant specifications are identified.
- An effort estimate is available.
- No unresolved blocking condition prevents work.
- Optional work has been explicitly selected, if applicable.

## 6. Definition of Done

A task is complete when:

- Its approved scope is implemented.
- Acceptance criteria are satisfied.
- Applicable tests and quality checks pass.
- No known blocking security or integrity defect remains.
- Relevant documentation is updated.
- Changes have been reviewed through a pull request.
- Changes are integrated into `main`.
- Verification evidence and actual effort are recorded.
- The corresponding issue and project status are updated.

Non-applicable checks shall be documented. Do not treat issue closure or a successful build alone as evidence of functional acceptance.

## 7. Branching Strategy

UniTrack uses short-lived branches and GitHub Flow. The `main` branch represents the integrated baseline. A branch should address one primary issue. No permanent `develop` branch is required.

Branch naming examples:

```text
feature/task-302-user-registration
chore/task-101-backend-setup
fix/task-404-weight-validation
test/task-603-concurrency
docs/task-701-user-guide
```

## 8. Commit Conventions

Commit messages follow Conventional Commits:

```text
type(scope): description
```

Supported types include `feat`, `fix`, `docs`, `test`, `chore`, `refactor`, `ci`, `build` and `perf`. Technical messages shall use English. Commits should be focused and understandable.

## 9. Pull Requests

Pull requests shall describe their purpose, related issues, verification evidence and limitations. Use `Closes #N` only when merging completes the corresponding issue. Self-review is required for the solo developer; external approval is not mandatory. Prefer small pull requests and remove merged working branches when appropriate.

## 10. Continuous Integration

Automated checks will be introduced in PH-01. Relevant checks shall include backend tests, frontend tests, linting, type checking, build verification and database integration tests as these capabilities become available. Once configured, applicable checks shall pass before merging implementation changes.

## 11. Testing and Evidence

Testing shall occur throughout development. Use the existing verification scenarios and traceability identifiers from the approved technical documentation. Record commands and results in issues or pull requests. Use synthetic data for demonstrations and tests. Credentials, session tokens and real academic data shall never be included in public evidence.

## 12. Change Control

Changes to approved requirements or architecture shall be documented and justified. Update affected specifications and tests together. Review dependencies and estimates at milestones, including the initial 20% contingency. New features shall not silently expand the MVP.

## 13. Release Management

Milestones shall be closed only after their mandatory acceptance gates are satisfied. Release tags and release notes will be introduced when preparing the portfolio release. Public deployment is conditional on security, operational readiness and available resources. A reproducible local demonstration remains a valid alternative.

## 14. Related Documentation

- [Development Roadmap](roadmap.md)
- [Software Requirements](requirements.md)
- [Business Rules](business-rules.md)
- [Software Architecture](../design/architecture.md)
- [REST API Design](../design/api-design.md)
- [User Interface Design](../design/ui-design.md)
- [Phase 0 Review](phase-0-review.md)

## 15. Status

Development workflow specified and ready for adoption. Operational enforcement begins during the implementation phases. Application implementation has not started.
