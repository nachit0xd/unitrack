
# UniTrack — User Interface and Experience Design

## Document Information

| Field | Value |
|---|---|
| Project | UniTrack |
| Document | User Interface and Experience Design |
| Version | 0.1 |
| Status | Initial Information Architecture Specification |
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

Detailed wireframes, form specifications,
interface states, and screen-specific accessibility
requirements will be completed during the
next design activity.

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

Detailed screen-specific behavior will
be specified during wireframe development.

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

Pending completion during the second
user interface design activity.

## 15. Detailed Forms and Dialogs

Pending completion during the second
user interface design activity.

## 16. Interface State Specifications

Pending completion during the second
user interface design activity.

## 17. Responsive and Accessibility Verification

Pending completion during the second
user interface design activity.

## 18. Interface Traceability

Pending completion during the second
user interface design activity.

## 19. Document Status

This document defines the initial
information architecture and user
experience specification.

The completed design elements include:

- Eight user experience principles.
- Ten primary page responsibilities.
- Ten planned dialog responsibilities.
- Public and authenticated navigation.
- Primary academic interaction flows.
- Shared layout responsibilities.
- Initial responsive navigation policy.

Detailed screen wireframes, component
placement, form behavior, interface states,
accessibility verification, and functional
traceability remain pending.

**Information architecture:** Initial specification complete.

**User experience principles:** Initial specification complete.

**Detailed interface design:** Pending.

**Frontend implementation:** Not started.

**Project phase:** Phase 0 - Planning and Design.
