
# UniTrack — User Interface and Experience Design

## Document Information

| Field | Value |
|---|---|
| Project | UniTrack |
| Document | User Interface and Experience Design |
| Version | 1.0 |
| Status | Initial Detailed UI/UX Design Specification |
| Project Phase | Phase 0 - Planning and Design |
| Interface Language | Spanish |
| Target Platform | Responsive Web Application |

## 1. Introduction

### 1.1. Purpose

This document defines the initial user interface
and user experience specification of UniTrack.

Its purpose is to establish the presentation
principles, information architecture, navigation
structure, page responsibilities, and primary
interaction flows of the application.

The interface shall remain consistent with
the approved functional requirements, business
rules, use cases, software architecture, and
REST API contracts.

### 1.2. Scope

The specification covers the public and
authenticated interfaces of the MVP.

It includes:

- User experience principles.
- Language and presentation conventions.
- Information architecture.
- Application navigation.
- Page catalog.
- Dialog catalog.
- Primary user flows.
- Shared layout responsibilities.

Detailed wireframes, form specifications, interface states and accessibility acceptance criteria are included in sections 14–18.

### 1.3. Related Specifications

- [Project Overview](../planning/project-overview.md)
- [Software Requirements](../planning/requirements.md)
- [Business Rules](../planning/business-rules.md)
- [Use Case Model](use-cases.md)
- [Software Architecture](architecture.md)
- [REST API Design](api-design.md)
- [Design System](design-system.md)

## 2. Target Users

The primary user is a university student
managing personal academic information.

The application assumes different levels
of technical experience.

Common user objectives include:

- Organizing academic periods.
- Managing courses and assessments.
- Recording grades and weights.
- Understanding academic performance.
- Estimating required passing grades.
- Reviewing upcoming assessments.
- Consulting previous academic periods.

The application shall not require knowledge
of database structures, programming, or
internal academic calculation algorithms.

## 3. User Experience Principles

| ID | Principle | Description |
|---|---|---|
| UX-001 | Clarity | Present meaningful and understandable information. |
| UX-002 | Consistency | Maintain common visual and interaction patterns. |
| UX-003 | Efficiency | Reduce unnecessary steps in frequent operations. |
| UX-004 | Error prevention | Validate input and confirm destructive operations. |
| UX-005 | State visibility | Communicate loading, errors, and operation outcomes. |
| UX-006 | User control | Allow cancellation and correction of information. |
| UX-007 | Accessibility | Support different devices and interaction capabilities. |
| UX-008 | Academic transparency | Distinguish partial, final, and estimated academic results. |

The user interface shall not misrepresent
derived academic information.

Current averages shall be distinguished
from final averages.

Required grade estimates shall clearly
communicate their assumptions and feasibility.

## 4. Presentation Conventions

### 4.1. Language

The initial application interface shall
use Spanish.

Source code, technical documentation,
API attributes, and development records
shall use English.

Application error codes shall be mapped
to appropriate Spanish messages.

A complete multilingual localization
system is outside the initial MVP.

### 4.2. Academic Values

Academic decimal values shall be presented
using Spanish decimal formatting.

Example:

    API value: "5.50"
    Display value: 5,50

The frontend shall normalize decimal
input according to the API contract.

Missing grades shall be displayed as
"Sin calificar" or an equivalent explicit
absence indicator.

Unavailable averages shall not be displayed
as numerical zero.

### 4.3. Temporal Information

Date-only values may use:

- DD/MM/YYYY.
- Localized textual date representations.

Timestamp-based information shall use
the configured presentation timezone.

The initial timezone is America/Santiago.

Times shall use the 24-hour format.

Date-only values shall preserve their
calendar-day semantics.

### 4.4. Academic Status Presentation

Academic status labels shall correspond
to the authoritative API status values.

Statuses shall be communicated through
text and, when useful, supplementary
color and iconography.

The frontend shall not infer course
approval from rounded display values.

## 5. Information Architecture

### 5.1. Public Area

The public application area includes:

- Landing page.
- Login page.
- Registration page.

Public pages shall provide clear navigation
between registration and authentication.

### 5.2. Authenticated Area

The authenticated application area includes:

- Academic dashboard.
- Academic periods.
- Course collections.
- Course details.
- Academic calendar.
- Personal profile, when supported.

Assessment management and performance
analysis are integrated into the academic
interfaces rather than requiring independent
primary navigation sections.

### 5.3. Hierarchical Academic Navigation

The academic information hierarchy is:

    Academic Period
      Course
        Assessment

Navigation shall preserve the relationship
between these resources.

The current viewed period and the active
academic period shall remain distinct.

### 5.4. Navigation Diagram

![Navigation Map](../diagrams/ui/navigation-map.svg)

[PlantUML source](../diagrams/ui/navigation-map.puml)

## 6. Application Navigation

### 6.1. Primary Navigation

The authenticated navigation shall provide:

| Spanish Label | Destination |
|---|---|
| Inicio | Academic dashboard |
| Períodos | Academic period management |
| Asignaturas | Active period course collection |
| Calendario | Academic calendar |

The personal profile entry shall be
available when the corresponding Should
functionality is implemented.

Logout shall remain accessible regardless
of the current authenticated page.

### 6.2. Active Period Selector

The application shall expose the selected
academic context through a shared
PeriodSelector component.

The active academic period shall remain
authoritative in the backend.

Changing the active period shall use
the dedicated activation operation.

Consulting a historical period shall
not automatically activate it.

### 6.3. Course Navigation Shortcut

The primary course navigation entry shall
resolve the active period and navigate to:

    /app/periods/:periodId/courses

When no active period exists, the user
shall be directed to academic period
management with contextual guidance.

### 6.4. Breadcrumb Navigation

Hierarchical academic pages shall provide
breadcrumb navigation when appropriate.

Breadcrumbs shall describe the currently
viewed academic context.

They shall not incorrectly represent the
active period when a different period
is being consulted.

### 6.5. Authentication Navigation

Protected content shall remain hidden
until authentication is verified.

An invalid session shall return the
user to the login context.

Successful registration shall direct
the user to login without establishing
an authenticated session automatically.

## 7. Page Catalog

| ID | Page | Route | Priority |
|---|---|---|---|
| UI-001 | Landing Page | / | Must |
| UI-002 | Login Page | /login | Must |
| UI-003 | Registration Page | /register | Must |
| UI-004 | Academic Dashboard | /app/dashboard | Must |
| UI-005 | Academic Periods | /app/periods | Must |
| UI-006 | Course Collection | /app/periods/:periodId/courses | Must |
| UI-007 | Course Details | /app/courses/:courseId | Must |
| UI-008 | Academic Calendar | /app/calendar | Must |
| UI-009 | User Profile | /app/profile | Should |
| UI-010 | Not Found Page | Unmatched routes | Technical Must |

Page identifiers are documentation
references rather than application data.

## 8. Page Responsibilities

### 8.1. UI-001 - Landing Page

The landing page shall introduce UniTrack
and its principal academic management
capabilities.

It shall provide clear entry points
for registration and login.

Unavailable future features shall not
be presented as implemented capabilities.

### 8.2. UI-002 - Login Page

The login page shall support email
and password authentication.

It shall communicate invalid credentials,
validation errors, request restrictions,
and submission progress.

Successful authentication shall open
the academic dashboard.

### 8.3. UI-003 - Registration Page

The registration page shall support
account creation using the approved
registration attributes.

Password requirements shall be visible
before submission.

Successful registration shall provide
clear feedback and a login destination.

### 8.4. UI-004 - Academic Dashboard

The dashboard shall present:

- Active academic period.
- Academic resource counts.
- Per-course performance information.
- Upcoming assessment summaries.
- Ungraded assessment summaries.

A period-wide average is not required
by the mandatory API contract.

The dashboard shall support a valid
empty state when no active period exists.

### 8.5. UI-005 - Academic Periods

The page shall support:

- Period collection consultation.
- Period creation and modification.
- Active period selection.
- Confirmed permanent deletion.
- Navigation to period courses.

Historical periods remain manageable
under the approved business rules.

### 8.6. UI-006 - Course Collection

The page shall present courses belonging
to the viewed academic period.

It shall support course creation and
navigation to course details.

Supported descriptive modification and
deletion actions may also be provided.

The page shall not require per-course
performance data that is unavailable
in the course collection API response.

### 8.7. UI-007 - Course Details

The course details page shall provide:

- Course identity and academic context.
- Current and final average information.
- Registered and graded weight information.
- Required passing grade estimation.
- Assessment collection.
- Assessment creation and modification.
- Grade management.
- Assessment scheduling.
- Conditional assessment deletion.
- Optional grading configuration.

The page shall distinguish unavailable,
partial, and final academic information.

### 8.8. UI-008 - Academic Calendar

The calendar shall provide month-based
consultation of authorized scheduled
academic information.

It shall support:

- Month navigation.
- Current-date navigation.
- Assessment item consultation.
- Chronological agenda representation.
- Supported scheduling actions.
- Optional custom event management.

The interface shall distinguish
assessments from custom events.

### 8.9. UI-009 - User Profile

The optional profile page shall display
the supported user representation.

Only display_name shall be editable
under the current API contract.

Email and lifecycle information shall
remain read-only.

Account deletion, email modification,
and password modification remain
outside the approved MVP.

### 8.10. UI-010 - Not Found Page

Unmatched frontend routes shall display
a controlled recovery page.

The recovery destination shall depend
on the current authentication state.

Protected resource errors shall not
reveal whether an inaccessible resource
belongs to another user.

## 9. Dialog Catalog

| ID | Dialog | Origin | Priority |
|---|---|---|---|
| DLG-001 | Create or edit period | UI-005 | Must |
| DLG-002 | Create or edit course | UI-006, UI-007 | Must |
| DLG-003 | Configure grading parameters | UI-007 | Should |
| DLG-004 | Create or edit assessment | UI-007 | Must |
| DLG-005 | Manage assessment grade | UI-007 | Must |
| DLG-006 | Schedule assessment | UI-007, UI-008 | Must |
| DLG-007 | Create or edit custom event | UI-008 | Should |
| DLG-008 | View calendar item | UI-008 | Must |
| DLG-009 | Confirm resource deletion | Management pages | Must |
| DLG-010 | Discard unsaved changes | Modified forms | Technical Must |

Dialog identifiers describe interaction
responsibilities rather than independent
API operations.

A dialog may use different presentations
on desktop and mobile devices.

## 10. Primary User Flows

### 10.1. First-Time Use

The initial user flow is:

1. Open the landing page.
2. Register an account.
3. Authenticate using the new credentials.
4. Open the empty academic dashboard.
5. Create or select an academic period.
6. Activate the academic period.
7. Create a course.
8. Register assessments.
9. Consult academic performance.

The initial application shall use
contextual empty-state guidance rather
than a mandatory multi-step onboarding
wizard.

### 10.2. Academic Management

The common academic management flow is:

1. Open the academic dashboard.
2. Navigate to the course collection.
3. Select a course.
4. Create or modify assessments.
5. Record grades or scheduling information.
6. Review updated academic indicators.

Frequent grade operations shall be
available without requiring a complete
assessment edit form.

### 10.3. Historical Period Consultation

The user may select and consult a
historical academic period.

This action shall not implicitly change
the active academic context.

Authorized historical data modifications
remain available.

### 10.4. Calendar Interaction

The user may navigate between calendar
months and inspect scheduled items.

Assessment items shall provide access
to the associated academic resource.

Supported custom events shall provide
their corresponding management actions.

### 10.5. Academic Flow Diagram

![Academic User Flow](../diagrams/ui/academic-user-flow.svg)

[PlantUML source](../diagrams/ui/academic-user-flow.puml)

## 11. Shared Layout Architecture

### 11.1. Public Layout

PublicLayout shall provide a consistent
presentation for public pages.

Authentication forms shall use a bounded,
responsive content width.

### 11.2. Protected Layout

AppLayout shall contain:

- Primary navigation.
- Application topbar.
- Active academic context.
- Main content region.
- Authentication-aware user actions.
- Shared feedback infrastructure.

### 11.3. Responsive Navigation

The initial viewport categories are:

| Category | Width |
|---|---|
| Mobile | Below 768px |
| Tablet | 768px to 1023px |
| Desktop | 1024px and above |

Desktop layouts shall use complete
sidebar navigation.

Tablet layouts may use compact sidebar
navigation.

Mobile layouts shall use an accessible
navigation drawer or equivalent menu.

Content shall adapt to available space.

Detailed screen-specific behavior is specified in section 17.

## 12. Optional Feature Presentation

Optional interfaces and controls shall
preserve the approved MVP priorities.

Unavailable features shall not appear
as working controls.

Optional profile management, grading
configuration, custom events, credits,
and course colors shall only be exposed
when their required capabilities are
implemented.

The initial interface shall remain
functional without these optional features.

## 13. Interface Safety and Consistency

The frontend shall not replace
authoritative backend validation.

Private content shall be isolated
according to authentication state.

Business mutations shall provide
appropriate success or failure feedback.

Conditional deletion shall present
the affected resource information
returned by the API.

Outdated deletion confirmations shall
require renewed user confirmation.

Academic representations shall remain
consistent with the approved API contracts.

## 14. Wireframe Specifications

### 14.1. Reference artifacts

The [wireframe inventory](../wireframes/README.md) indexes all twenty screen layouts, ten dialogs and twelve state snapshots, with direct links to the [editable Figma source](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design). Desktop frames are 1440 × 1024; mobile frames are 390 × 844. The visual review was approved by the project owner. Designs contain synthetic information; static SVGs are not a functioning application.

### 14.2. Screen composition and data sources

| Screen | Composition and primary action | Data and behavior |
|---|---|---|
| UI-001 | Public header, value proposition, features, registration/login links | No academic data request; session recovery only when needed. |
| UI-002 | Email and password form | API-002; API-004 for session recovery; generic credential failure. |
| UI-003 | Name, email, password and local confirmation | API-001; redirect to login on success. |
| UI-004 | Active context, metric cards, course performance, upcoming and ungraded lists | API-033; up to ten items per assessment list; full counts; no mandatory period average. |
| UI-005 | Period cards, active indicator, create/edit/activate/delete | API-007–012, API-034; historical consultation does not activate. |
| UI-006 | Course cards and contextual creation | API-013/014; base Course data only, no per-card performance requests; edit/delete through API-016/017/035. |
| UI-007 | Course identity, current/final averages, required grade, segmented weights, assessments and actions | API-015/020/025 on entry; API-024 when needed, not redundantly; mutations API-016–023, preview API-035/036. |
| UI-008 | Month controls, calendar grid, selected-day agenda and upcoming list | API-026/027; API-021/022 for assessment detail/scheduling; optional API-028–032/037. |
| UI-009 | Editable display name, read-only email and account dates | API-005/006; Should. |
| UI-010 | Controlled not-found message and recovery navigation | No direct resource operation; destination depends on authenticated context. |

Show academic status from the API, not rounded display values. Show null grades as “Sin calificar” and absent averages as unavailable. Distinguish graded, registered ungraded and unallocated weights. Required grade estimates cover all remaining weight and flag incomplete planning. For example, 55% graded, 80% registered, current average 5.18 and required grade 2.56 use the approved reference example. A rounded display must not imply an incorrect pass decision.

Collections shall implement API pagination and ordering as applicable. Course and assessment actions shall preserve the currently viewed academic context; hidden optional features shall not expose inactive controls. Desktop assessment cards in the reference may be implemented as a table or accessible list without changing the API contract.

## 15. Detailed Forms and Dialogs

### 15.1. Shared form behavior

Trim descriptive names and normalize email according to the backend contract. Use explicit labels and associated help/errors; required fields cannot be blank. Frontend validation is preliminary. Submit decimal strings with at most two decimal positions, normalizing Spanish decimal commas to a dot without rounding invalid inputs. Do not coerce missing grades to zero. PATCH sends changed fields only, using null to clear nullable fields, and rejects empty updates. Retain input on recoverable errors; prevent duplicate submissions. Cancel without submitting; confirm discarding modified forms. Do not store passwords or private form contents in persistent browser storage.

### 15.2. Authentication and profile

Registration: display_name (1–100 characters), email (valid, up to 254), password (15–128 characters) and a local matching confirmation not sent to API-001. Login: email/password using API-002; do not reject valid existing credentials based on registration-only rules. Permit password manager and paste support. Profile: only display_name editable via API-006; email and timestamps read-only. Follow the approved architecture security policy, including protected cookies and CSRF headers.

### 15.3. Dialog contracts

| Dialog | Fields and validation | Operation and outcome |
|---|---|---|
| DLG-001 | name 1–100; required start_date/end_date; end >= start | API-007/010; new period inactive; refresh period list. |
| DLG-002 | name 1–150; optional code 1–30; optional integer credits 0–2147483647 and #RRGGBB color (Could) | API-013/016; defaults 1.00/7.00/4.00; custom scale only when supported; refresh collection. |
| DLG-003 | min_grade, max_grade, passing_grade in 0–100; min < max; passing inclusive; existing grades compatible | API-018 (Should); reject conflicts without rescaling; refresh performance. |
| DLG-004 | name 1–150; description up to 2000; positive weight <=100 and resulting sum <=100; nullable grade in course scale; optional exclusive schedule | API-019/022; when editing subtract old weight before preliminary total check; backend authoritative. |
| DLG-005 | Grade in course scale, max two decimals; explicit remove action | API-022 grade string or null; preserve other fields; refresh performance. |
| DLG-006 | None, date-only or date/time; offset-aware timestamp, valid local date/time | API-022; clear obsolete modality explicitly; refresh calendar and assessment data. |
| DLG-007 | title 1–150; description up to 2000; one required start modality; optional matching end >= start | API-028/031 (Should); clear incompatible temporal fields; refresh calendar. |
| DLG-008 | Read-only type, title, schedule, context and available actions | API-021/026/030; use assessment or event operations as appropriate. |
| DLG-009 | Target, affected counts, active-period consequence, irreversible warning | Preview API-034–037 and DELETE API-011/017/023/032 with If-Match; require explicit confirmation. |
| DLG-010 | Unsaved change warning | Local cancel/discard action; no API request. |

Date-only values preserve their day. Timed input uses America/Santiago; reject nonexistent local times and explicitly resolve ambiguous times before sending an offset-aware value. Optional features remain hidden until supported.

### 15.4. Conditional deletion and conflicts

Fetch the deletion preview and its ETag before opening the confirmation. Show the target and affected counts, and warn when an active period is removed. Independent custom events survive academic period deletion. Do not hold backend locks during confirmation. Send If-Match only after explicit consent; a 412 requires a fresh preview and renewed consent, not automatic retry. On 428 fetch the required preview; on inaccessible resource show a generic unavailable message. On an uncertain outcome refresh authoritative data before offering another mutation.

### 15.5. Data refresh and feedback

After a confirmed mutation invalidate affected TanStack Query data: periods and active context, course collection/details, assessment list, performance, required grade, calendar and dashboard as relevant. Never show success before the API confirms it. Do not automatically retry mutations. On protected 401 clear private query cache and authentication state, then redirect to login. Logout failure must not be presented as confirmed server-side revocation.

## 16. Interface State Specifications

| ID | State | Required behavior |
|---|---|---|
| UIS-001 | Initial loading | Show loading indicator and hide unverified private data. |
| UIS-002 | Refreshing | Preserve valid displayed data and announce refresh. |
| UIS-003 | Empty collection | Explain absence; provide relevant create action. |
| UIS-004 | No active period | Direct user to create/select and explicitly activate a period. |
| UIS-005 | No graded assessments | Show unavailable average and explain first grade requirement. |
| UIS-006 | Incomplete planning | Display unallocated weight and qualify estimates. |
| UIS-007 | Field validation error | Associate persistent error with field; retain input. |
| UIS-008 | Submission pending | Disable repeat submit; communicate progress. |
| UIS-009 | Mutation success | Show confirmation and refresh dependent data. |
| UIS-010 | Retrieval error | Persistent safe message and limited GET retry. |
| UIS-011 | Invalid session | Clear private data and redirect to login. |
| UIS-012 | Unknown mutation outcome | Explain uncertainty and refresh before retrying. |

The state snapshots are indexed in the [wireframe inventory](../wireframes/README.md). States may coexist when appropriate (for example, incomplete planning and no graded assessments).

### 16.1. API error presentation

| Application code | Spanish message or action |
|---|---|
| INVALID_CREDENTIALS | El correo electrónico o la contraseña son incorrectos. |
| EMAIL_ALREADY_REGISTERED | Ya existe una cuenta con este correo electrónico. |
| AUTHENTICATION_REQUIRED | Tu sesión ha finalizado. Inicia sesión nuevamente. |
| CSRF_VALIDATION_FAILED | No se pudo verificar la solicitud. Vuelve a cargar la página. |
| RESOURCE_NOT_FOUND | El recurso solicitado no está disponible. |
| VALIDATION_ERROR | Revisa los campos indicados. |
| ASSESSMENT_WEIGHT_EXCEEDED | La ponderación total no puede superar el 100%. |
| GRADING_SCALE_CONFLICT | La escala propuesta es incompatible con calificaciones existentes. |
| CONCURRENT_MODIFICATION | La información cambió. Actualízala antes de continuar. |
| DELETION_PREVIEW_CHANGED | Revisa nuevamente las consecuencias de la eliminación. |
| DELETION_CONFIRMATION_REQUIRED | Confirma las consecuencias antes de eliminar. |
| RATE_LIMIT_EXCEEDED | Has realizado demasiados intentos. Inténtalo más tarde. |
| OPERATION_OUTCOME_UNKNOWN | No se pudo confirmar el resultado. Comprueba la información antes de repetir. |
| SERVICE_UNAVAILABLE / INTERNAL_ERROR | No se pudo completar la solicitud. Inténtalo más tarde. |
| MALFORMED_REQUEST / UNSUPPORTED_MEDIA_TYPE | No se pudo procesar la solicitud. |

Use stable error codes, safe field-level messages and request identifiers when useful; never expose internal errors or submitted secrets. Honor Retry-After when supplied.

## 17. Responsive and Accessibility Verification

### 17.1. Responsive behavior

| Screen | Mobile adaptation |
|---|---|
| UI-001 | Stacked hero and feature cards. |
| UI-002/003 | Single-column bounded forms. |
| UI-004 | Stacked metric cards and academic summaries. |
| UI-005/006 | Vertical resource cards and contextual actions. |
| UI-007 | Stacked metrics, weight visualization and assessment cards; all actions remain available by scrolling. |
| UI-008 | Compact calendar with day indicators and agenda alternative. |
| UI-009/010 | Single-column profile and recovery content. |

All ten mobile reference frames have a 64px topbar outside a 390 × 780 vertical overflow viewport; the six protected mobile screens use a Lucide menu icon. Content can extend beyond the viewport. The owner confirmed scrolling in Figma. Desktop starts at 1024px, compact tablet navigation at 768px; below 768px use mobile navigation. Verify at 360, 768 and 1440 CSS pixels during implementation. Tablet behavior is specified but no separate tablet frame set is required. Mobile dialogs must fit available width and scroll internally if necessary. Avoid nested inaccessible scrolling, horizontal overflow and focus obscuration.

### 17.2. Accessibility acceptance plan

| ID | Criterion | Verification |
|---|---|---|
| UI-TC-001 | Keyboard operation and logical order | Navigate all links, forms, menus and dialogs without a pointer. |
| UI-TC-002 | Visible, unobscured focus | Verify focus contrast and visibility with sticky navigation. |
| UI-TC-003 | Explicit labels | Inspect accessible names, required fields and icon-only buttons. |
| UI-TC-004 | Text/non-text contrast | Verify applicable WCAG 2.2 AA thresholds on rendered states. |
| UI-TC-005 | Status without color | Inspect labels, icon semantics and textual weights. |
| UI-TC-006 | Targets | Prefer 44 × 44 CSS px; verify applicable AA minimum and spacing. |
| UI-TC-007 | Dialog behavior | Verify focus entry/trap/return, Escape and safe cancellation. |
| UI-TC-008 | Validation feedback | Verify errors associated with fields and announced appropriately. |
| UI-TC-009 | Responsive reflow | Test 360/768/1440 widths and text zoom; no unnecessary overflow. |
| UI-TC-010 | Mobile scrolling | Reach every action while keeping topbar usable. |
| UI-TC-011 | Reduced motion | Respect prefers-reduced-motion. |
| UI-TC-012 | Status announcements | Verify loading, errors and success with assistive technology. |
| UI-TC-013 | Academic correctness | Null grades, partial/final distinction, feasibility and rounding edge cases. |
| UI-TC-014 | Deletion and uncertainty | Verify updated preview and no duplicate mutation after uncertain result. |
| UI-TC-015 | Private context | Verify session expiry, logout and cross-user cache isolation. |

The design review and frame geometry/scroll settings have been checked. Runtime WCAG conformance, keyboard behavior, accessibility tree, exact rendered contrast across all states and functional tests remain pending. No accessibility certification is claimed.

## 18. Interface Traceability

### 18.1. Use case and API mapping

| Interface | Use cases | API operations | Principal components |
|---|---|---|---|
| UI-001 | Navigation support | — | CMP-001, CMP-011, CMP-033 |
| UI-002 | UC-002 | API-002, API-004 | CMP-001, CMP-003/004/010/018 |
| UI-003 | UC-001 | API-001 | CMP-001, CMP-003/004/010/018 |
| UI-004 | UC-033/034 | API-033 | CMP-027/029/032 |
| UI-005 | UC-006–011 | API-007–012, API-034 | CMP-015/026/034 |
| UI-006 | UC-012/013/015/016/018 | API-013/014/016/017/035 | CMP-015/025/028 |
| UI-007 | UC-014–026 | API-015–025, API-035/036 | CMP-012/013/014/029/030 |
| UI-008 | UC-024/027–032 | API-021/022/026–032/037 | CMP-031/032 |
| UI-009 | UC-004/005 | API-005/006 | CMP-003/010 |
| UI-010 | Recovery support | — | CMP-021/022 |
| AppLayout | UC-002/003/010 | API-003/004/008/012 | CMP-023–026 |

| Dialog | Use cases | API operations |
|---|---|---|
| DLG-001 | UC-006/008 | API-007/010 |
| DLG-002 | UC-012/015/018 | API-013/016 |
| DLG-003 | UC-017 | API-018 |
| DLG-004 | UC-019/021 | API-019/022 |
| DLG-005 | UC-023 | API-022 |
| DLG-006 | UC-024 | API-022 |
| DLG-007 | UC-029/031 | API-028/031 |
| DLG-008 | UC-020/027/030 | API-021/026/030 |
| DLG-009 | UC-009/016/022/032 | API-011/017/023/032/034–037 |
| DLG-010 | Local interaction support | — |

### 18.2. Functional requirement mapping

| Requirements | UI coverage |
|---|---|
| FR-001–005 | UI-002/003/009 and AppLayout |
| FR-006/007 | All protected interfaces and authentication guards |
| FR-008–013 | UI-005, AppLayout, DLG-001/009 |
| FR-014–020 | UI-006/007, DLG-002/003/009 |
| FR-021–027 | UI-007/008, DLG-004–006/009 |
| FR-028–032 | UI-007, UI-004 performance summaries |
| FR-033–037 | UI-008, DLG-006–009 |
| FR-038–040 | UI-004 |

The existing Use Case and REST API specifications remain authoritative for exact FR/UC/API relationships. UI coverage is documentary, not evidence of implementation. All 34 use cases and 37 operations are represented by the combined interface and dialog mappings. Optional features retain their original priorities.

## 19. Document Status

**Information architecture:** Complete for Phase 0.
**Detailed UI design:** Complete for Phase 0; owner visual review approved.
**Visual artifacts:** 20 screens, 10 dialogs, 12 interface states and 4 flows in Figma; 42 SVG snapshots in the repository.
**Interactive prototype:** Optional; full navigation prototype not built.
**Frontend implementation:** Not started.
**Runtime accessibility and functional verification:** Pending.
**Project phase:** Phase 0 - Planning and Design; Day 7 remains pending.
