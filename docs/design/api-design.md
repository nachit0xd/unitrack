
# UniTrack — REST API Design

## Document Information

| Field | Value |
|---|---|
| Project | UniTrack |
| Document | REST API Design Specification |
| Version | 1.0 |
| Status | Initial API Design Specification |
| Project Phase | Phase 0 - Planning and Design |
| API Version | v1 |
| Specification Standard | OpenAPI 3.1 |

## 1. Introduction

### 1.1. Purpose

This document defines the initial REST API contract
of UniTrack.

The API establishes the communication boundary
between the React frontend and the FastAPI backend.

Its purpose is to specify resource representations,
HTTP operations, authentication requirements,
validation policies, response semantics, error
contracts, and functional traceability.

### 1.2. Scope

The specification covers the six functional modules
of the approved MVP:

- User Management.
- Academic Management.
- Assessment Management.
- Performance Analysis.
- Academic Calendar.
- Academic Dashboard.

The contract includes mandatory operations and planned
optional functionality.

The presence of an optional endpoint in this
specification does not imply that it has been
implemented.

### 1.3. Related Specifications

- [Project Overview](../planning/project-overview.md)
- [Software Requirements](../planning/requirements.md)
- [Business Rules](../planning/business-rules.md)
- [Use Case Model](use-cases.md)
- [Database Design](database-design.md)
- [Software Architecture](architecture.md)
- [OpenAPI Reference Contract](openapi.yaml)

## 2. API Design Principles

The API shall follow resource-oriented HTTP conventions.

The principal design objectives are:

- Consistent resource naming.
- Explicit request and response contracts.
- Server-side authentication and authorization.
- Predictable error handling.
- Precise academic numeric representation.
- Compatibility with the approved business rules.
- Separation between persistence models and
  public resource representations.
- Support for independent frontend and backend testing.

The API shall not expose database implementation
details or sensitive authentication information.

Business logic shall remain within application
services and domain components rather than HTTP routers.

## 3. General API Conventions

### 3.1. Base Path and Versioning

The initial API base path is:

    /api/v1

The API version is independent of the application
release version.

Backward-compatible additions may remain within v1.

Incompatible contract changes shall be reviewed
for future API versioning.

### 3.2. Naming Conventions

| Element | Convention |
|---|---|
| Resource paths | English, plural, kebab-case |
| JSON attributes | English, snake_case |
| Resource identifiers | UUID strings |
| Operation identifiers | Unique snake_case names |
| API documentation identifiers | API-NNN |
| Application error codes | UPPER_SNAKE_CASE |

### 3.3. HTTP Methods

| Method | Responsibility |
|---|---|
| GET | Retrieve resources or derived information. |
| POST | Create resources or execute explicit actions. |
| PATCH | Partially update resources. |
| DELETE | Permanently remove resources. |

PUT is not required by the initial contract.

GET requests shall not perform user-requested
business mutations.

Internal authentication activity tracking and
operational logging may occur during request handling.

### 3.4. Transport and Content Types

Production communication shall use HTTPS.

Local development may use HTTP through the approved
development configuration.

Request and successful response bodies shall use:

    application/json

Controlled error responses shall use:

    application/problem+json

JSON representations shall use UTF-8 encoding.

### 3.5. Successful Responses

Individual resources shall be returned directly.

Composite representations may contain several
related objects when required by a use case.

Successful responses shall not require an additional
success boolean.

A 204 response shall contain no response body.

## 4. Data Representation

### 4.1. Identifiers

Resource identifiers shall be represented as
canonical UUID strings.

Malformed identifiers shall produce validation errors.

Valid identifiers that do not resolve to an authorized
resource shall produce 404 responses.

Identifiers are immutable.

### 4.2. Academic Decimal Values

Academic numeric attributes shall use JSON strings.

Examples:

    "1.00"
    "4.50"
    "30.00"
    "100.00"

Input values may contain zero, one, or two
decimal positions.

Scientific notation, non-finite values,
decimal commas, and JSON numeric values shall
not be accepted for academic decimal attributes.

The supported numeric domain is 0.00 to 100.00,
subject to attribute-specific constraints.

Academic decimal responses shall contain exactly
two decimal positions.

Backend calculations shall use Decimal arithmetic.

The frontend shall not determine academic outcomes
from rounded display values.

### 4.3. Calendar Dates

Date-only values shall use:

    YYYY-MM-DD

Calendar dates shall not undergo timezone conversion.

### 4.4. Timestamps

Timestamp inputs shall use RFC 3339 representations
with explicit UTC offsets or the UTC designator.

Timestamp responses shall be normalized to UTC.

The initial presentation timezone is America/Santiago.

Non-finite temporal values and invalid calendar
representations shall be rejected.

Ambiguous local times shall be resolved by supplying
an explicit offset.

Nonexistent local times shall be rejected by the
frontend scheduling interface.

The backend interprets offset-aware inputs as
absolute instants.

### 4.5. Null Values

Null represents absence of information.

Missing grades shall not be represented as zero.

Unavailable academic averages shall not be
represented as zero.

Optional scheduling attributes shall use null
when no scheduling information is available.

### 4.6. Partial Updates

PATCH operations shall follow these semantics:

- Omitted attributes remain unchanged.
- Explicit null clears a nullable attribute.
- Explicit values replace existing values.
- Unknown attributes shall be rejected.
- Non-editable attributes shall be rejected.
- Empty update objects shall be rejected.
- Validation shall consider the complete resulting
  resource state.

PATCH request bodies shall not use application
defaults to replace omitted attributes.

## 5. Authentication and Request Security

### 5.1. Authentication Mechanism

Authentication uses opaque sessions persisted
in PostgreSQL.

The browser transports the session token through
an HttpOnly cookie.

The production cookie name is:

    __Host-unitrack_session

The local development cookie name is:

    unitrack_session

Only the configured cookie for the corresponding
environment shall be accepted.

The API shall never return raw session credentials
inside JSON response bodies.

### 5.2. Public Operations

The initial public operations are:

- POST /auth/register
- POST /auth/login

POST /auth/logout supports absent or already
invalid sessions to permit safe repeated logout.

All other functional operations require a valid
authenticated session.

### 5.3. Protected Resource Ownership

The acting user identity shall be derived from
validated session information.

Client-supplied ownership identifiers shall not
establish authorization.

Resource queries shall restrict results to the
authenticated user's authorized resources.

An inaccessible resource shall be represented
as a nonexistent resource through a 404 response.

### 5.4. CSRF Protection

State-changing requests shall provide:

- An Origin header matching APP_ORIGIN.
- X-CSRF-Protection with value 1.
- The supported JSON content type when a body exists.

This policy also applies to account registration,
login, and logout.

GET requests do not require the mutation-specific
CSRF header.

### 5.5. Sensitive Response Handling

Private and authentication-related responses
shall include:

    Cache-Control: no-store

Passwords, password hashes, raw session tokens,
session token hashes, and database credentials
shall not appear in response bodies.

### 5.6. Request Identification

Application responses shall include X-Request-ID.

The backend shall generate or safely validate
request identifiers according to its logging policy.

Request identifiers shall support diagnostics
without exposing sensitive information.

## 6. HTTP Response Statuses

| Status | Meaning |
|---|---|
| 200 | Successful retrieval or update. |
| 201 | Successful resource creation. |
| 204 | Successful operation without a response body. |
| 400 | Malformed request or malformed required header. |
| 401 | Invalid credentials or authentication required. |
| 403 | Request security policy rejected. |
| 404 | Resource nonexistent or inaccessible. |
| 409 | Business or concurrent state conflict. |
| 412 | Deletion confirmation no longer matches. |
| 415 | Unsupported request media type. |
| 422 | Request validation failed. |
| 428 | Required deletion confirmation missing. |
| 429 | Request rate limit exceeded. |
| 500 | Unexpected internal error. |
| 503 | Service unavailable or uncertain operation outcome. |

Successful resource creation shall provide
a Location header when the created resource
has an independently accessible API URI.

A successful mutation response shall not be
returned before transaction commit confirmation.

## 7. Error Representation

### 7.1. Problem Details

The API uses RFC 9457 Problem Details with
application-specific extension attributes.

Example:

    {
      "type": "urn:unitrack:problem:validation-error",
      "title": "Request validation failed",
      "status": 422,
      "detail": "One or more fields are invalid.",
      "code": "VALIDATION_ERROR",
      "request_id": "6c8e2410-bdb7-4d17-9c22-3cdd158eab10",
      "errors": [],
      "context": {}
    }

### 7.2. Error Attributes

| Attribute | Purpose |
|---|---|
| type | Stable problem type identifier. |
| title | Short human-readable problem description. |
| status | HTTP response status. |
| detail | Description of the individual occurrence. |
| code | Stable application error identifier. |
| request_id | Request diagnostic identifier. |
| errors | Field-specific validation errors. |
| context | Additional safe problem information. |

Field errors contain:

- field
- code
- message

Sensitive submitted values shall not be returned
inside validation error responses.

### 7.3. Application Error Catalog

| Code | HTTP Status |
|---|---:|
| MALFORMED_REQUEST | 400 |
| INVALID_CREDENTIALS | 401 |
| AUTHENTICATION_REQUIRED | 401 |
| CSRF_VALIDATION_FAILED | 403 |
| RESOURCE_NOT_FOUND | 404 |
| EMAIL_ALREADY_REGISTERED | 409 |
| ASSESSMENT_WEIGHT_EXCEEDED | 409 |
| GRADING_SCALE_CONFLICT | 409 |
| CONCURRENT_MODIFICATION | 409 |
| DELETION_PREVIEW_CHANGED | 412 |
| UNSUPPORTED_MEDIA_TYPE | 415 |
| VALIDATION_ERROR | 422 |
| DELETION_CONFIRMATION_REQUIRED | 428 |
| RATE_LIMIT_EXCEEDED | 429 |
| INTERNAL_ERROR | 500 |
| SERVICE_UNAVAILABLE | 503 |
| OPERATION_OUTCOME_UNKNOWN | 503 |

### 7.4. Error Translation

Expected database integrity violations shall be
translated into controlled application errors.

Internal constraint names, SQL statements,
stack traces, and sensitive database information
shall not be exposed directly.

The frontend shall use stable error codes
rather than matching human-readable error text.

### 7.5. Validation and Conflict Distinction

An intrinsically invalid submitted value shall
produce a 422 response.

A valid submitted value that conflicts with
the current persisted academic state may
produce a 409 response.

Examples:

- Negative assessment weight: 422.
- Valid assessment weight exceeding the
  remaining registered weight: 409.
- Invalid grading scale boundaries: 422.
- Valid scale incompatible with existing grades: 409.

### 7.6. Authentication Errors

Authentication failures shall use generic
credential failure messages.

Protected requests without valid authentication
shall return 401.

The authentication challenge shall use the
documented application session scheme.

Rate-limited responses shall include Retry-After.

Explicit duplicate-account registration errors
may reveal that an email is already registered.

This remains a known MVP limitation.

## 8. Collection Responses

### 8.1. Pagination Representation

Paginated collections shall use:

    {
      "items": [],
      "pagination": {
        "limit": 50,
        "offset": 0,
        "total": 0,
        "has_more": false
      }
    }

### 8.2. Pagination Parameters

| Parameter | Default | Constraint |
|---|---:|---|
| limit | 50 | Integer from 1 to 100. |
| offset | 0 | Non-negative integer. |

The total represents the number of authorized
records matching the requested filters.

has_more indicates whether additional matching
records exist after the returned page.

### 8.3. Empty Collections

An authorized empty collection shall return
200 with an empty items array.

A collection belonging to a nonexistent or
inaccessible parent shall return 404.

### 8.4. Ordering

Collection ordering shall be deterministic.

| Collection | Default Ordering |
|---|---|
| Academic periods | start_date DESC, id ASC |
| Courses | name ASC, id ASC |
| Assessments | created_at ASC, id ASC |
| Calendar events | created_at DESC, id ASC |
| Upcoming assessments | Local date, modality, instant, id |

Offset pagination does not provide a stable
snapshot across independently executed requests.

The MVP does not guarantee that collection pages
remain unchanged during concurrent modifications.

## 9. Endpoint Catalog

All routes in this section are relative to /api/v1.

### 9.1. User Management — MOD-001

| ID | Method | Path | Priority |
|---|---|---|---|
| API-001 | POST | /auth/register | Must |
| API-002 | POST | /auth/login | Must |
| API-003 | POST | /auth/logout | Must |
| API-004 | GET | /auth/session | Must |
| API-005 | GET | /users/me | Should |
| API-006 | PATCH | /users/me | Should |

### 9.2. Academic Management — MOD-002

| ID | Method | Path | Priority |
|---|---|---|---|
| API-007 | POST | /academic-periods | Must |
| API-008 | GET | /academic-periods | Must |
| API-009 | GET | /academic-periods/{period_id} | Must |
| API-010 | PATCH | /academic-periods/{period_id} | Must |
| API-011 | DELETE | /academic-periods/{period_id} | Must |
| API-012 | POST | /academic-periods/{period_id}/activate | Must |
| API-013 | POST | /academic-periods/{period_id}/courses | Must |
| API-014 | GET | /academic-periods/{period_id}/courses | Must |
| API-015 | GET | /courses/{course_id} | Must |
| API-016 | PATCH | /courses/{course_id} | Must |
| API-017 | DELETE | /courses/{course_id} | Must |
| API-018 | PATCH | /courses/{course_id}/grading-parameters | Should |
| API-034 | GET | /academic-periods/{period_id}/deletion-preview | Must |
| API-035 | GET | /courses/{course_id}/deletion-preview | Must |

### 9.3. Assessment Management — MOD-003

| ID | Method | Path | Priority |
|---|---|---|---|
| API-019 | POST | /courses/{course_id}/assessments | Must |
| API-020 | GET | /courses/{course_id}/assessments | Must |
| API-021 | GET | /assessments/{assessment_id} | Must |
| API-022 | PATCH | /assessments/{assessment_id} | Must |
| API-023 | DELETE | /assessments/{assessment_id} | Must |
| API-036 | GET | /assessments/{assessment_id}/deletion-preview | Must |

### 9.4. Performance Analysis — MOD-004

| ID | Method | Path | Priority |
|---|---|---|---|
| API-024 | GET | /courses/{course_id}/performance | Must |
| API-025 | GET | /courses/{course_id}/required-grade | Must |

### 9.5. Academic Calendar — MOD-005

| ID | Method | Path | Priority |
|---|---|---|---|
| API-026 | GET | /calendar | Must |
| API-027 | GET | /calendar/upcoming-assessments | Must |
| API-028 | POST | /calendar-events | Should |
| API-029 | GET | /calendar-events | Should |
| API-030 | GET | /calendar-events/{event_id} | Should |
| API-031 | PATCH | /calendar-events/{event_id} | Should |
| API-032 | DELETE | /calendar-events/{event_id} | Should |
| API-037 | GET | /calendar-events/{event_id}/deletion-preview | Should |

### 9.6. Academic Dashboard — MOD-006

| ID | Method | Path | Priority |
|---|---|---|---|
| API-033 | GET | /dashboard | Must |

### 9.7. Endpoint Summary

| Module | Operations |
|---|---:|
| User Management | 6 |
| Academic Management | 14 |
| Assessment Management | 6 |
| Performance Analysis | 2 |
| Academic Calendar | 8 |
| Academic Dashboard | 1 |
| Total | 37 |

The catalog contains 28 mandatory operations
and nine Should operations.

Optional credits and color functionality retain
Could priority within existing course operations.

The endpoint catalog does not imply that all
planned optional features are available.

## 10. Request and Response Contract Summary

Detailed machine-readable schemas are maintained
in the OpenAPI reference contract.

The following table establishes the relationship
between operations and their principal representations.

| Operation | Request Schema | Success Status | Response Schema |
|---|---|---:|---|
| API-001 | RegisterRequest | 201 | User |
| API-002 | LoginRequest | 200 | AuthenticationSession |
| API-003 | None | 204 | None |
| API-004 | None | 200 | AuthenticationSession |
| API-005 | None | 200 | User |
| API-006 | UserUpdate | 200 | User |
| API-007 | AcademicPeriodCreate | 201 | AcademicPeriod |
| API-008 | Query parameters | 200 | AcademicPeriodPage |
| API-009 | None | 200 | AcademicPeriod |
| API-010 | AcademicPeriodUpdate | 200 | AcademicPeriod |
| API-011 | If-Match | 204 | None |
| API-012 | None | 200 | AcademicPeriod |
| API-013 | CourseCreate | 201 | Course |
| API-014 | Query parameters | 200 | CoursePage |
| API-015 | None | 200 | CourseDetails |
| API-016 | CourseUpdate | 200 | Course |
| API-017 | If-Match | 204 | None |
| API-018 | GradingParametersUpdate | 200 | Course |
| API-019 | AssessmentCreate | 201 | Assessment |
| API-020 | Query parameters | 200 | AssessmentPage |
| API-021 | None | 200 | Assessment |
| API-022 | AssessmentUpdate | 200 | Assessment |
| API-023 | If-Match | 204 | None |
| API-024 | None | 200 | CoursePerformance |
| API-025 | None | 200 | RequiredGrade |
| API-026 | Query parameters | 200 | CalendarMonth |
| API-027 | Query parameters | 200 | AssessmentOverviewPage |
| API-028 | CalendarEventCreate | 201 | CalendarEvent |
| API-029 | Query parameters | 200 | CalendarEventPage |
| API-030 | None | 200 | CalendarEvent |
| API-031 | CalendarEventUpdate | 200 | CalendarEvent |
| API-032 | If-Match | 204 | None |
| API-033 | None | 200 | Dashboard |
| API-034 | None | 200 | DeletionPreview |
| API-035 | None | 200 | DeletionPreview |
| API-036 | None | 200 | DeletionPreview |
| API-037 | None | 200 | DeletionPreview |

Path identifiers, authentication cookies,
and required security headers are implicit
in this summary.

## 11. User Management Contracts

### 11.1. Registration

Registration requires:

- display_name
- email
- password

Display names shall contain meaningful text
and shall not exceed 100 characters.

Email addresses shall be validated, normalized,
and limited to 254 characters.

Passwords shall satisfy the approved password
policy defined in Software Architecture.

Successful registration shall return the new
public user representation.

It shall not automatically create an authenticated
session.

Duplicate normalized emails shall produce
EMAIL_ALREADY_REGISTERED.

### 11.2. Login

Login requires:

- email
- password

Successful authentication shall return basic
authenticated identity information and the
absolute session expiration.

The server shall issue a new session cookie
only after successful session persistence.

Raw session tokens shall not be included
in the JSON response.

### 11.3. Logout

Logout shall revoke the current session
and expire its cookie.

A missing or already invalid session may
produce a successful 204 response.

A database failure that prevents verification
of revocation shall not be reported as a
successful logout.

### 11.4. Authentication State Recovery

GET /auth/session shall return the current
authenticated identity and absolute expiration.

Invalid sessions shall produce 401.

This operation is mandatory independently
of optional user profile functionality.

### 11.5. User Profile

The public User representation contains:

- id
- display_name
- email
- created_at
- updated_at

The profile update operation accepts only
display_name.

Email modification, password modification,
and account deletion remain outside the
approved MVP.

## 12. Academic Management Contracts

### 12.1. Academic Period Representation

AcademicPeriod contains:

- id
- name
- start_date
- end_date
- is_active
- created_at
- updated_at

The owner is determined through authenticated
identity rather than a client-supplied user_id.

### 12.2. Academic Period Creation

Creation requires name, start_date, and end_date.

New academic periods shall initially be inactive.

Overlapping academic periods are permitted.

The end date shall not precede the start date.

### 12.3. Academic Period Updates

Editable attributes are:

- name
- start_date
- end_date

The is_active attribute shall not be modified
through generic period update operations.

### 12.4. Academic Period Activation

Activation shall use the dedicated action:

    POST /academic-periods/{period_id}/activate

The service shall coordinate active period
replacement transactionally.

Repeated activation of an already active
period shall remain successful.

### 12.5. Academic Period Consultation

Period collections may use the optional
is_active filter.

Historical period consultation shall not
modify the active academic context.

### 12.6. Course Representation

Course contains:

- id
- academic_period_id
- name
- code
- credits
- min_grade
- max_grade
- passing_grade
- color
- created_at
- updated_at

### 12.7. Course Creation

Course creation requires a name.

The parent period is resolved from the path.

Default grading parameters are:

| Parameter | Default |
|---|---|
| min_grade | 1.00 |
| max_grade | 7.00 |
| passing_grade | 4.00 |

Custom grading configuration retains
Should priority.

Credits and colors retain Could priority.

Optional attributes associated with unavailable
features shall not be silently accepted.

### 12.8. Course Updates

Generic course updates may modify:

- name
- code
- credits, when supported
- color, when supported

Course identifiers and parent academic
periods are immutable.

### 12.9. Grading Parameter Updates

Grading configuration shall use the
dedicated grading-parameters endpoint.

The service shall validate:

- The supported academic numeric domain.
- Minimum grade below maximum grade.
- Passing grade within the scale.
- Compatibility of all existing grades.

Validation and persistence shall follow
the approved concurrency protocol.

### 12.10. Course Details

CourseDetails combines:

- course: Course
- performance: CoursePerformance

Course details shall include academic
performance information.

Assessment collections are retrieved
through separate assessment endpoints.

### 12.11. Academic Resource Deletion

Academic period and course deletion
require conditional confirmation.

Approved database cascade policies
shall remove the corresponding dependent
academic resources.

Independent custom events shall remain stored.

## 13. Assessment Management Contracts

### 13.1. Assessment Representation

Assessment contains:

- id
- course_id
- name
- description
- weight
- grade
- scheduled_date
- scheduled_at
- created_at
- updated_at

### 13.2. Assessment Creation

Creation requires name and weight.

Other descriptive, grading, and scheduling
attributes are optional.

Individual weight shall be greater than zero
and less than or equal to 100.

Total registered course weight shall not
exceed 100.

Grades shall respect the parent course scale.

Missing grades shall be represented by null.

### 13.3. Assessment Collection Filters

The grading_status filter supports:

- graded
- ungraded

The schedule_status filter supports:

- scheduled
- unscheduled

Grading and scheduling filters may be combined.

An ungraded assessment does not necessarily
represent an undelivered assessment.

### 13.4. Assessment Updates

Editable attributes are:

- name
- description
- weight
- grade
- scheduled_date
- scheduled_at

Grade management and scheduling use the
same partial update endpoint.

Weight, grading, and scheduling constraints
shall be validated against the resulting state.

### 13.5. Grade Removal

An explicit null grade shall remove
the current recorded grade.

An omitted grade shall preserve the
existing recorded value.

### 13.6. Scheduling Modalities

An assessment may be:

- Unscheduled.
- Scheduled for a calendar date.
- Scheduled for an absolute instant.

Both scheduling fields may be null.

Both scheduling fields shall not contain
non-null values simultaneously.

Changing scheduling modality requires
explicitly clearing an incompatible
previously stored value.

### 13.7. Assessment Deletion

Assessment deletion requires conditional
confirmation.

Deleting an assessment removes its contribution
to derived academic information and its
calendar representation.

## 14. Performance Analysis Contracts

### 14.1. Course Performance

CoursePerformance contains:

| Attribute | Representation |
|---|---|
| registered_weight | Decimal string |
| graded_weight | Decimal string |
| ungraded_weight | Decimal string |
| unallocated_weight | Decimal string |
| current_average | Decimal string or null |
| final_average | Decimal string or null |
| status | Academic status identifier |

The weight identities are:

    registered_weight =
        graded_weight + ungraded_weight

    unallocated_weight =
        100 - registered_weight

The current average shall use only
assessments with non-null grades.

The final average shall remain unavailable
until the graded weight reaches 100%.

Academic calculations shall follow the
approved Business Rules specification.

### 14.2. Academic Status

The proposed API status vocabulary is:

- NOT_STARTED
- IN_PROGRESS
- PASS_GUARANTEED
- PASS_UNREACHABLE
- PASSED
- FAILED

Status determination and precedence shall
remain consistent with the Business Rules
document.

Status identifiers shall not depend on
frontend display language.

### 14.3. Required Grade Representation

RequiredGrade contains:

- passing_grade
- remaining_weight
- unallocated_weight
- required_average
- minimum_possible_final_average
- maximum_possible_final_average
- feasibility
- is_estimate

Remaining weight includes both registered
ungraded weight and unallocated weight.

### 14.4. Passing Feasibility

| Value | Meaning |
|---|---|
| POSSIBLE | Passing remains achievable. |
| GUARANTEED | Passing is guaranteed by the current result. |
| UNREACHABLE | Passing is mathematically unreachable. |
| COMPLETED | No remaining weight exists. |

Feasibility shall be determined before
presentation rounding.

When passing is guaranteed, the displayed
required average is the minimum course grade.

When passing is unreachable or the course
is complete, required_average shall be null.

The estimate flag shall indicate whether
unallocated assessment weight remains.

### 14.5. Derived Information Consistency

Course performance and required grade
responses shall use consistent source
grades, weights, and grading parameters.

Derived academic information shall not
be independently editable.

## 15. Academic Calendar Contracts

### 15.1. Calendar Month

The calendar endpoint requires:

- year
- month

The supported query year range is 1–9998.

The month must range from 1 to 12.

The month shall be evaluated using the
configured presentation timezone.

The response contains:

- year
- month
- timezone
- items

The calendar includes authorized scheduled
assessments and supported custom events
independently of the active academic period.

### 15.2. Calendar Item Representation

CalendarItem contains:

- type
- id
- title
- course_id
- course_name
- color
- start_date
- end_date
- start_at
- end_at

The type discriminator identifies:

- assessment
- custom_event

Course-related attributes are null for
independent custom events.

Calendar items are derived representations,
not independently editable persisted records.

### 15.3. Calendar Intersection

Timestamp-based month boundaries shall
use a half-open interval:

    [month_start, next_month_start)

Date-only event end dates are inclusive.

An event spanning multiple months shall
be included in each intersecting month.

Timestamp-based duration events shall
use half-open duration intervals.

A timestamp-based point event shall
be included when its instant belongs
to the requested month.

### 15.4. Upcoming Assessments

Upcoming assessments shall follow
the temporal rules defined in the
Database Design document.

Unscheduled assessments shall be excluded.

Date-only assessments remain upcoming
throughout their scheduled calendar day.

Timestamp-based assessments remain
upcoming until their scheduled instant.

Upcoming assessments are ordered by:

1. Local calendar date.
2. Date-only assessments before timed assessments.
3. Scheduled instant.
4. Resource identifier.

### 15.5. Custom Calendar Events

CalendarEvent contains:

- id
- title
- description
- start_date
- end_date
- start_at
- end_at
- created_at
- updated_at

Event creation requires a title and
exactly one start modality.

The end modality is optional and
shall match the start modality.

The end cannot precede the start.

Custom event modification shall validate
the complete resulting event state.

Custom event deletion requires
conditional confirmation.

## 16. Academic Dashboard Contract

### 16.1. Active Context

The dashboard shall represent the
currently active academic period.

It shall not accept an arbitrary period
identifier that changes its context.

### 16.2. Dashboard Representation

Dashboard contains:

- active_period
- summary
- courses
- upcoming_assessments
- ungraded_assessments

The active_period attribute is nullable.

The course list contains performance
summaries for every course in the
active academic period.

### 16.3. Dashboard Summary

DashboardSummary contains:

- course_count
- assessment_count
- graded_assessment_count
- ungraded_assessment_count
- upcoming_assessment_count

Counts shall represent all matching
records within the active period.

### 16.4. Assessment Summary Collections

Upcoming and ungraded assessment
collections shall contain at most
ten items each.

Upcoming assessments shall use the
calendar ordering policy.

Ungraded assessments shall prioritize
scheduled assessments in chronological
order, followed by unscheduled
assessments.

Identifiers shall provide deterministic
tie-breaking.

A graded assessment may still be upcoming
according to its scheduling information.

The ungraded collection includes assessments
with null grades regardless of scheduling.

### 16.5. Empty Active Context

When no active period exists, the API
shall return 200 with:

- active_period equal to null.
- All summary counts equal to zero.
- Empty course and assessment collections.

This is a valid application state.

### 16.6. Consistent Dashboard Reads

Dashboard counts, course summaries,
and assessment collections shall be
derived from a consistent academic
data snapshot.

A period-wide average is not required
by the mandatory initial contract.

## 17. Conditional Resource Deletion

### 17.1. Deletion Preview

The following operations provide
deletion confirmation previews:

- API-034
- API-035
- API-036
- API-037

DeletionPreview contains:

- resource_type
- resource_id
- resource_name
- affected
- is_active_period
- irreversible

The affected object contains resource
counts, including the target resource.

The is_active_period flag is true only
when the target is the active academic
period.

### 17.2. Confirmation Fingerprint

The preview response provides a
strong ETag identifying the relevant
deletion state.

The fingerprint shall include:

- Resource type and identifier.
- Authenticated ownership context.
- Relevant target resource state.
- Dependent resource identifiers.
- Relevant dependent resource state.

Canonical serialization and deterministic
ordering shall be used.

A SHA-256 fingerprint may represent
this canonical state.

Resource counts alone are insufficient.

The preview shall be generated from
a consistent data snapshot.

### 17.3. Conditional Deletion

The client shall submit the preview
fingerprint through If-Match.

The application shall require one
strong confirmation identifier.

Wildcard and weak entity tags shall
not satisfy the confirmation policy.

The service shall acquire the required
locks and reconstruct the current
deletion state within the transaction.

The operation shall execute only
when the supplied fingerprint matches.

### 17.4. Deletion Outcomes

| Condition | Status |
|---|---:|
| Matching confirmation and successful deletion | 204 |
| Target nonexistent or inaccessible | 404 |
| Invalid confirmation header format | 400 |
| Confirmation does not match current state | 412 |
| Required confirmation absent | 428 |

### 17.5. Confirmation Workflow

The frontend shall retrieve the preview,
display the consequences, and request
explicit user confirmation.

No database locks shall remain held
while awaiting user interaction.

An outdated confirmation shall require
an updated preview and a new confirmation.

The fingerprint validates resource state;
it does not independently prove human consent.

### 17.6. Deletion Sequence Diagram

![Conditional Resource Deletion](../diagrams/api/deletion-confirmation.svg)

[PlantUML source](../diagrams/api/deletion-confirmation.puml)

## 18. Request Lifecycle

A protected mutation follows the
established architectural sequence:

1. Verify applicable request security policies.
2. Resolve the authenticated identity.
3. Validate the submitted data.
4. Resolve resource ownership.
5. Acquire required transaction locks.
6. Retrieve current authoritative state.
7. Validate business rules.
8. Persist the operation.
9. Confirm transaction commit.
10. Serialize the authorized response.

Request processing order shall avoid
unnecessary disclosure of protected
resource information.

The precise precedence of simultaneous
request validation and authentication
failures shall remain consistent with
the implementation security policy.

![Protected Mutation Lifecycle](../diagrams/api/request-lifecycle.svg)

[PlantUML source](../diagrams/api/request-lifecycle.puml)

## 19. Concurrency and Client Behavior

### 19.1. Transactional Consistency

The API shall preserve the approved
database locking protocols.

Mutations shall not leave academic
resources in invalid states.

Database integrity and application
validation remain complementary.

### 19.2. Retry Policy

GET requests may be retried in a
limited manner after transient failures.

Mutations shall not be automatically
retried by default.

General idempotency-key persistence
is outside the initial contract.

### 19.3. Uncertain Operation Outcomes

When a commit result cannot be confirmed,
the client shall not assume that the
operation failed or succeeded.

The API may return OPERATION_OUTCOME_UNKNOWN
when it can identify this condition.

The client shall refresh the relevant
resource information before offering
another mutation.

### 19.4. Ordinary Concurrent Updates

General optimistic version checking
is not required by the initial MVP.

Ordinary descriptive modifications
follow a last-committed-write policy.

Academic integrity constraints remain
mandatory regardless of update order.

### 19.5. Authentication Failure Handling

A protected response with status 401
shall invalidate the corresponding
client authentication context.

Private cached information shall be
cleared according to Software Architecture.

A login failure shall instead be handled
within the authentication form.

## 20. OpenAPI Reference Specification

### 20.1. Contract Artifact

The machine-readable API design is maintained in:

[OpenAPI Reference Contract](openapi.yaml)

The specification uses OpenAPI 3.1.

### 20.2. Reusable Components

Reusable definitions include:

- Request schemas.
- Response resource schemas.
- Pagination representations.
- Problem Details responses.
- Path and query parameters.
- Request security headers.
- Cookie authentication schemes.

### 20.3. Specification Generator

The reference contract is generated by:

[OpenAPI Generator](../tools/generate_openapi.py)

The generator uses the Python standard library.

It produces a JSON representation compatible
with YAML 1.2 syntax.

Generation command:

    python docs/tools/generate_openapi.py

The generated contract shall remain under
version control.

Changes shall be made through the generator
or an explicitly approved replacement
documentation workflow.

### 20.4. Documentation Extensions

The reference contract uses:

| Extension | Purpose |
|---|---|
| x-unitrack-id | Stable API operation identifier. |
| x-priority | MVP implementation priority. |
| x-use-cases | Associated use case identifiers. |

Optional field priorities may also be
represented through x-priority.

### 20.5. Implementation Compatibility

FastAPI shall generate an implementation
OpenAPI document from its routers and schemas.

The implementation contract shall be verified
against the approved reference design.

Optional operations may remain unimplemented
until their corresponding features are delivered.

Not every business rule can be represented
as a JSON Schema constraint.

Application behavior shall also be verified
through automated tests.

### 20.6. Documentation Availability

Interactive API documentation may be available
during local development.

Public production exposure of Swagger UI and
the generated OpenAPI endpoint shall be
reviewed during deployment preparation.

Operational endpoints such as health checks
are outside the 37-operation functional catalog.

## 21. API Traceability

### 21.1. Traceability Objectives

API traceability establishes the relationship
between functional requirements, business rules,
use cases, API operations, and application modules.

An API operation may support several use cases.

A use case may require several API operations.

Technical supporting operations do not necessarily
represent independent functional use cases.

### 21.2. Use Case Traceability Matrix

| Use Case | API Operations | Responsible Module |
|---|---|---|
| UC-001 | API-001 | MOD-001 |
| UC-002 | API-002, API-004 | MOD-001 |
| UC-003 | API-003 | MOD-001 |
| UC-004 | API-005 | MOD-001 |
| UC-005 | API-006 | MOD-001 |
| UC-006 | API-007 | MOD-002 |
| UC-007 | API-008 | MOD-002 |
| UC-008 | API-009, API-010 | MOD-002 |
| UC-009 | API-034, API-011 | MOD-002 |
| UC-010 | API-012 | MOD-002 |
| UC-011 | API-008, API-009 | MOD-002 |
| UC-012 | API-013 | MOD-002 |
| UC-013 | API-014 | MOD-002 |
| UC-014 | API-015, API-024 | MOD-002, MOD-004 |
| UC-015 | API-016 | MOD-002 |
| UC-016 | API-035, API-017 | MOD-002 |
| UC-017 | API-018 | MOD-002 |
| UC-018 | API-013, API-016 | MOD-002 |
| UC-019 | API-019 | MOD-003 |
| UC-020 | API-020, API-021 | MOD-003 |
| UC-021 | API-022 | MOD-003 |
| UC-022 | API-036, API-023 | MOD-003 |
| UC-023 | API-022 | MOD-003 |
| UC-024 | API-022 | MOD-003 |
| UC-025 | API-015, API-024 | MOD-004 |
| UC-026 | API-025 | MOD-004 |
| UC-027 | API-026 | MOD-005 |
| UC-028 | API-027 | MOD-005 |
| UC-029 | API-028 | MOD-005 |
| UC-030 | API-029, API-030 | MOD-005 |
| UC-031 | API-031 | MOD-005 |
| UC-032 | API-037, API-032 | MOD-005 |
| UC-033 | API-033 | MOD-006 |
| UC-034 | API-033 | MOD-006 |

API-004 additionally supports application
initialization and authentication state recovery.

This technical capability remains mandatory
independently of profile functionality.

### 21.3. Functional Requirement Traceability

| Requirements | API Operations | Responsibility |
|---|---|---|
| FR-001 to FR-005 | API-001 to API-006 | Registration, authentication, logout, and profile. |
| FR-006, FR-007 | API-004 and all protected operations | Authentication and resource authorization. |
| FR-008 to FR-013 | API-007 to API-012, API-034 | Academic period management. |
| FR-014 to FR-020 | API-013 to API-018, API-035 | Course management and grading configuration. |
| FR-021 to FR-027 | API-019 to API-023, API-036 | Assessment, grade, and scheduling management. |
| FR-028 to FR-032 | API-015, API-024, API-025 | Academic performance calculations. |
| FR-033 to FR-035 | API-026, API-027 | Calendar and upcoming assessment consultation. |
| FR-036, FR-037 | API-028 to API-032, API-037 | Custom event management. |
| FR-038 to FR-040 | API-033 | Active academic dashboard. |

### 21.4. Business Rule Traceability

| Rule | Related API Operations | Contract Contribution |
|---|---|---|
| BR-001 | API-001 | Unique immutable user identity. |
| BR-002 | API-001, API-002 | Normalized email and duplicate handling. |
| BR-003 | Protected operations | Authenticated resource context. |
| BR-004 | API-002, API-003, API-004 | Authentication session lifecycle. |
| BR-005 | Protected resource operations | Ownership-based access control. |
| BR-006 | API-007 | Authenticated period ownership. |
| BR-007 | API-007, API-008 | Multiple periods per user. |
| BR-008 | API-007, API-010 | Required period attributes. |
| BR-009 | API-007, API-010 | Valid academic period dates. |
| BR-010 | API-008, API-012, API-033 | Single active period context. |
| BR-011 | API-012 | Atomic active period replacement. |
| BR-012 | API-034, API-011 | Confirmed cascading period deletion. |
| BR-013 | API-008, API-009, API-014 | Historical period consultation. |
| BR-014 | API-013, API-014 | Mandatory parent period. |
| BR-015 | API-013, API-016 | Valid course descriptive attributes. |
| BR-016 | API-013, API-018 | Default and custom grading parameters. |
| BR-017 | API-013, API-018 | Valid grading scale boundaries. |
| BR-018 | API-013, API-018 | Passing grade within scale. |
| BR-019 | API-018, API-022 | Existing grade compatibility. |
| BR-020 | API-035, API-017 | Confirmed cascading course deletion. |
| BR-021 | API-019, API-020 | Mandatory parent course. |
| BR-022 | API-019, API-022 | Required assessment information. |
| BR-023 | API-019, API-022 | Valid individual assessment weight. |
| BR-024 | API-019, API-022 | Registered weight cannot exceed 100%. |
| BR-025 | API-019, API-022, API-024 | Incomplete weight allocation. |
| BR-026 | API-019, API-021, API-022 | Optional assessment grade. |
| BR-027 | API-019, API-022 | Course-specific grade validation. |
| BR-028 | API-019 to API-022 | Null represents missing grades. |
| BR-029 | API-015, API-024, API-025, API-033 | Derived indicator consistency. |
| BR-030 | API-022 | Explicit null grade removal. |
| BR-031 | API-015, API-024 | Current weighted average. |
| BR-032 | API-015, API-024 | Null average without graded weight. |
| BR-033 | API-024 | Final average availability. |
| BR-034 | API-015, API-024, API-025, API-033 | Derived information representations. |
| BR-035 | API-025 | Required grade over remaining weight. |
| BR-036 | API-025 | Final average bounds and feasibility. |
| BR-037 | Academic numeric operations | Decimal serialization and precision. |
| BR-038 | API-019, API-022, API-026, API-027 | Derived assessment scheduling. |
| BR-039 | API-026, API-028 to API-032, API-037 | Independent custom events. |
| BR-040 | API-033 | Active academic period dashboard. |

### 21.5. Non-Functional Requirement Traceability

| Requirement | API Design Contribution |
|---|---|
| NFR-001 | Password input restrictions and sensitive field exclusion. |
| NFR-002 | Session establishment, validation, expiration, and revocation. |
| NFR-003 | Protected resource ownership verification. |
| NFR-004 | Input schemas, CSRF protection, and controlled error handling. |
| NFR-005 | No secret configuration values in API representations. |
| NFR-006 | HTTPS production transport. |
| NFR-007 | Request validation and database integrity translation. |
| NFR-008 | Transactional mutation semantics and conditional deletion. |
| NFR-009 | Decimal string representation and backend calculations. |
| NFR-010 | Persistent resource retrieval and mutation contracts. |
| NFR-011 | Paginated collections and bounded query parameters. |
| NFR-012 | Consolidated and consistent dashboard response. |
| NFR-013 | Consistent resource and error representations. |
| NFR-014 | Presentation-independent JSON resources. |
| NFR-015 | Structured validation feedback supporting accessible forms. |
| NFR-016 | Stable application error codes and field-level errors. |
| NFR-017 | Resource-oriented modular API operations. |
| NFR-018 | Naming conventions and reusable schemas. |
| NFR-019 | Version-controlled reference contract. |
| NFR-020 | Standard HTTP and JSON communication. |
| NFR-021 | Planned contract and integration verification. |
| NFR-022 | OpenAPI documentation and functional traceability. |

API design contributes to these requirements
without independently proving their fulfillment.

### 21.6. Application Service Mapping

| Module | Principal Application Services | API Operations |
|---|---|---|
| MOD-001 | AuthenticationService, UserService | API-001 to API-006 |
| MOD-002 | AcademicPeriodService, CourseService | API-007 to API-018, API-034, API-035 |
| MOD-003 | AssessmentService | API-019 to API-023, API-036 |
| MOD-004 | PerformanceService | API-024, API-025 |
| MOD-005 | CalendarService, CalendarEventService | API-026 to API-032, API-037 |
| MOD-006 | DashboardService | API-033 |

The service names represent planned
responsibility boundaries.

They do not require every service to
be implemented as a Python class.

PerformanceService may also support
course detail and dashboard operations.

Conditional deletion shall be coordinated
by the service owning the target resource,
using shared confirmation utilities.

### 21.7. Traceability Summary

| Element | Design Coverage |
|---|---|
| Functional modules | 6 of 6 |
| Use cases | 34 of 34 |
| Functional requirements | 40 considered |
| Non-functional requirements | 22 considered |
| Business rules | 40 mapped |
| API operations | 37 specified |

Traceability represents planned design
coverage rather than verified implementation
compliance.

Changes to functional requirements or
business rules shall trigger a review
of affected API contracts.

## 22. API Verification Scenarios

### 22.1. Verification Strategy

API verification shall evaluate the externally
observable behavior of the application.

Tests shall verify:

- HTTP response status codes.
- Request and response schemas.
- Authentication cookie behavior.
- Resource authorization.
- Academic business rule enforcement.
- Error representations.
- Transactional mutation outcomes.
- Conditional deletion.
- Pagination and ordering.
- Derived academic calculations.

Tests shall use isolated application and
database resources.

### 22.2. Authentication and Security Scenarios

| ID | Scenario | Expected Result |
|---|---|---|
| API-TC-001 | Register a valid account | 201; public user returned without password hash. |
| API-TC-002 | Register a duplicate normalized email | 409 EMAIL_ALREADY_REGISTERED. |
| API-TC-003 | Register with an invalid password | 422 VALIDATION_ERROR. |
| API-TC-004 | Login with valid credentials | 200 and protected session cookie. |
| API-TC-005 | Login with invalid credentials | 401 INVALID_CREDENTIALS. |
| API-TC-006 | Retrieve a valid authentication session | 200 with identity and expiration. |
| API-TC-007 | Retrieve session without valid cookie | 401 AUTHENTICATION_REQUIRED. |
| API-TC-008 | Logout from a valid session | 204; session revoked and cookie expired. |
| API-TC-009 | Reuse a revoked session token | 401 AUTHENTICATION_REQUIRED. |
| API-TC-010 | Repeat logout without an active session | 204 with cookie expiration. |
| API-TC-011 | Submit mutation without CSRF header | 403 CSRF_VALIDATION_FAILED. |
| API-TC-012 | Submit mutation from unauthorized Origin | 403 CSRF_VALIDATION_FAILED. |
| API-TC-013 | Exceed login attempt restrictions | 429 with Retry-After. |
| API-TC-014 | Access another user's academic resource | 404 RESOURCE_NOT_FOUND. |
| API-TC-015 | Inspect private response caching policy | Cache-Control is no-store. |
| API-TC-016 | Update profile with an ownership or secret field | 422 VALIDATION_ERROR. |

### 22.3. Academic Management Scenarios

| ID | Scenario | Expected Result |
|---|---|---|
| API-TC-017 | Create a valid academic period | 201; period initially inactive. |
| API-TC-018 | Create period with reversed dates | 422 VALIDATION_ERROR. |
| API-TC-019 | Retrieve an empty period collection | 200 with empty items. |
| API-TC-020 | Activate a second academic period | 200; previous period deactivated. |
| API-TC-021 | Activate an already active period | 200 without unnecessary state changes. |
| API-TC-022 | Modify is_active through generic PATCH | 422 VALIDATION_ERROR. |
| API-TC-023 | Consult a historical academic period | 200; active context unchanged. |
| API-TC-024 | Create course with default grading parameters | 201 with 1.00, 7.00, and 4.00 defaults. |
| API-TC-025 | Retrieve courses for an inaccessible period | 404 RESOURCE_NOT_FOUND. |
| API-TC-026 | Retrieve course details | 200 with course and performance objects. |
| API-TC-027 | Modify a course parent identifier | 422 VALIDATION_ERROR. |
| API-TC-028 | Submit mathematically invalid grading parameters | 422 VALIDATION_ERROR. |
| API-TC-029 | Submit scale incompatible with existing grades | 409 GRADING_SCALE_CONFLICT. |

### 22.4. Assessment Management Scenarios

| ID | Scenario | Expected Result |
|---|---|---|
| API-TC-030 | Create assessment with valid weight | 201 and Assessment representation. |
| API-TC-031 | Create assessment with weight zero | 422 VALIDATION_ERROR. |
| API-TC-032 | Create assessment exceeding accumulated weight | 409 ASSESSMENT_WEIGHT_EXCEEDED. |
| API-TC-033 | Modify weight while preserving total of 100% | 200. |
| API-TC-034 | Register grade outside the course scale | 422 VALIDATION_ERROR. |
| API-TC-035 | Register grade within the course scale | 200. |
| API-TC-036 | Clear an existing grade using null | 200 with grade equal to null. |
| API-TC-037 | Omit grade in a descriptive update | Existing grade remains unchanged. |
| API-TC-038 | Submit an academic decimal as a JSON number | 422 VALIDATION_ERROR. |
| API-TC-039 | Submit more than two decimal positions | 422 VALIDATION_ERROR. |
| API-TC-040 | Submit both scheduling modalities | 422 VALIDATION_ERROR. |
| API-TC-041 | Change scheduling modality explicitly | 200 with valid resulting scheduling fields. |
| API-TC-042 | Submit a timestamp without timezone offset | 422 VALIDATION_ERROR. |
| API-TC-043 | Filter assessments by grading status | 200 with matching authorized records. |

### 22.5. Performance Analysis Scenarios

| ID | Scenario | Expected Result |
|---|---|---|
| API-TC-044 | Consult course without graded assessments | Current average is null. |
| API-TC-045 | Consult partially graded course | Current weighted average is correct. |
| API-TC-046 | Consult completely graded course | Final average is available. |
| API-TC-047 | Required grade with unallocated weight | Remaining weight includes unallocated weight. |
| API-TC-048 | Consult mathematically guaranteed passing | GUARANTEED and minimum supported target grade. |
| API-TC-049 | Consult mathematically unreachable passing | UNREACHABLE and null required_average. |
| API-TC-050 | Consult completed course required grade | COMPLETED and null required_average. |

### 22.6. Calendar and Dashboard Scenarios

| ID | Scenario | Expected Result |
|---|---|---|
| API-TC-051 | Consult calendar with invalid month | 422 VALIDATION_ERROR. |
| API-TC-052 | Consult calendar with scheduled assessment | Assessment appears without duplicated persistence. |
| API-TC-053 | Consult event spanning multiple months | Event appears in each intersecting month. |
| API-TC-054 | Consult upcoming date-only assessment scheduled today | Assessment remains upcoming throughout the local day. |
| API-TC-055 | Consult upcoming assessments containing unscheduled records | Unscheduled records are excluded. |
| API-TC-056 | Create custom event without start modality | 422 VALIDATION_ERROR. |
| API-TC-057 | Create event with incompatible temporal modalities | 422 VALIDATION_ERROR. |
| API-TC-058 | Create event ending before its start | 422 VALIDATION_ERROR. |
| API-TC-059 | Consult dashboard without active period | 200 with null active_period and empty summaries. |
| API-TC-060 | Consult dashboard with active period | Only the active period contributes academic data. |
| API-TC-061 | Consult dashboard with more than ten matching assessments | Complete counts and at most ten items per summary collection. |

### 22.7. Conditional Deletion Scenarios

| ID | Scenario | Expected Result |
|---|---|---|
| API-TC-062 | Retrieve a valid deletion preview | 200 with accurate affected counts and ETag. |
| API-TC-063 | Delete resource without If-Match | 428 DELETION_CONFIRMATION_REQUIRED. |
| API-TC-064 | Delete resource with wildcard confirmation | 400 MALFORMED_REQUEST. |
| API-TC-065 | Delete resource with matching confirmation | 204 without response body. |
| API-TC-066 | Delete resource after dependent state changes | 412 DELETION_PREVIEW_CHANGED. |
| API-TC-067 | Replace a dependent record without changing affected counts | Previous fingerprint becomes invalid. |
| API-TC-068 | Delete an academic period with custom events | Dependent academic records removed; custom events preserved. |
| API-TC-069 | Retrieve resource after successful deletion | 404 RESOURCE_NOT_FOUND. |

### 22.8. General Contract Scenarios

| ID | Scenario | Expected Result |
|---|---|---|
| API-TC-070 | Submit malformed JSON | 400 MALFORMED_REQUEST. |
| API-TC-071 | Submit unsupported request content type | 415 UNSUPPORTED_MEDIA_TYPE. |
| API-TC-072 | Submit an empty PATCH object | 422 VALIDATION_ERROR. |
| API-TC-073 | Submit an unknown request attribute | 422 VALIDATION_ERROR. |
| API-TC-074 | Submit limit above maximum | 422 VALIDATION_ERROR. |
| API-TC-075 | Retrieve collection with deterministic pagination | Correct items and pagination metadata. |
| API-TC-076 | Trigger controlled application error | Valid application/problem+json representation. |
| API-TC-077 | Trigger a validation failure involving sensitive input | Submitted secret values are not exposed. |
| API-TC-078 | Submit conflicting assessment mutations concurrently | Invalid total weight is prevented. |
| API-TC-079 | Simulate an uncertain commit result | Failure does not claim a confirmed rollback. |
| API-TC-080 | Compare mandatory implementation operations with OpenAPI | Implemented HTTP contracts match the approved specification. |

### 22.9. Verification Requirements

The scenarios involving custom events,
profile functionality, or custom grading
parameters apply when the corresponding
Should features are implemented.

Concurrency scenarios shall use independent
connections and coordinated operations.

Academic calculation scenarios shall compare
responses against independently verified
expected results.

API contract validation shall not replace
behavioral testing.

All eighty scenarios are planned verification
cases rather than completed test results.

## 23. API Design Decisions and Limitations

### 23.1. API Design Decisions

| ID | Decision |
|---|---|
| APID-001 | Resource-oriented versioned REST API. |
| APID-002 | snake_case JSON attributes and kebab-case resource paths. |
| APID-003 | Direct individual resource representations. |
| APID-004 | Offset-based collection pagination. |
| APID-005 | Decimal strings for academic numeric values. |
| APID-006 | UTC timestamp responses and date-only preservation. |
| APID-007 | Explicit distinction between omitted and null PATCH fields. |
| APID-008 | RFC 9457 Problem Details error representations. |
| APID-009 | Stable application-specific error codes. |
| APID-010 | Cookie-based authenticated ownership verification. |
| APID-011 | Dedicated active academic period operation. |
| APID-012 | Unified partial assessment update operation. |
| APID-013 | Separate derived academic performance contracts. |
| APID-014 | Month-based academic calendar retrieval. |
| APID-015 | Active-period dashboard aggregation. |
| APID-016 | Conditional deletion through preview fingerprints. |
| APID-017 | No automatic mutation retries by default. |
| APID-018 | Version-controlled OpenAPI reference contract. |

### 23.2. Initial Limitations

The initial API does not provide:

- General resource version checking for PATCH.
- General mutation idempotency keys.
- Cursor-based pagination.
- Bulk academic mutation endpoints.
- External integration authentication.
- Real-time update subscriptions.
- Institutional resource access.
- Advanced historical analytics.
- Public account recovery operations.

Offset pagination may return changing
collection contents during concurrent
resource modifications.

Ordinary concurrent descriptive updates
may replace previously committed changes.

The optional feature contract shall be
implemented according to the approved
MVP priorities.

### 23.3. Specification Boundaries

The OpenAPI reference contract describes
the planned HTTP interface.

It does not independently guarantee:

- Valid academic calculations.
- Resource ownership enforcement.
- Correct transaction isolation.
- Security policy correctness.
- Concurrent integrity preservation.
- Successful production deployment.

These properties require implementation
and automated behavioral verification.

## 24. Related Documentation

- [Project Overview](../planning/project-overview.md)
- [Software Requirements](../planning/requirements.md)
- [Business Rules](../planning/business-rules.md)
- [Use Case Model](use-cases.md)
- [Database Design](database-design.md)
- [Software Architecture](architecture.md)
- [OpenAPI Reference Contract](openapi.yaml)
- [OpenAPI Generator](../tools/generate_openapi.py)
- [User Interface and Experience Design](ui-design.md)
- [Design System](design-system.md)

### References

- [HTTP Semantics - RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)
- [Additional HTTP Status Codes - RFC 6585](https://www.rfc-editor.org/rfc/rfc6585)
- [Problem Details for HTTP APIs - RFC 9457](https://www.rfc-editor.org/rfc/rfc9457)
- [Date and Time on the Internet - RFC 3339](https://www.rfc-editor.org/rfc/rfc3339)
- [JSON - RFC 8259](https://www.rfc-editor.org/rfc/rfc8259)
- [OpenAPI Specification 3.1](https://spec.openapis.org/oas/v3.1.0)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)

## 25. Document Status

This document establishes the initial
REST API design specification of UniTrack.

The specification includes:

- Versioned REST API conventions.
- Authentication and authorization contracts.
- Academic numeric and temporal representations.
- Standardized error responses.
- Collection pagination and ordering.
- Thirty-seven planned HTTP operations.
- Twenty-eight mandatory operations.
- Nine Should operations.
- Request and response schema definitions.
- Academic performance contracts.
- Calendar and dashboard representations.
- Conditional deletion workflows.
- OpenAPI 3.1 reference contract.
- Eighteen API design decisions.
- Functional and business rule traceability.
- Eighty preliminary API verification scenarios.

The API specification covers the thirty-four
approved use cases and the six functional
application modules.

Optional feature implementation remains
subject to the approved MVP priorities.

API implementation, contract compatibility
verification, and automated behavioral
testing remain pending.

**API design status:** Initial specification complete.

**OpenAPI reference status:** Generated design contract.

**Implementation status:** Not started.

**Verification status:** Pending.

**Project phase:** Phase 0 - Planning and Design.
