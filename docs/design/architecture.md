
# UniTrack — Software Architecture

## Document Information

| Field | Value |
|---|---|
| Project | UniTrack |
| Document | Software Architecture Specification |
| Version | 1.2 |
| Status | Initial Architecture and API-Aligned Specification |
| Project Phase | Phase 0 - Planning and Design |
| Architectural Style | Client-Server / Modular Monolith |

## 1. Introduction

### 1.1. Purpose

This document defines the initial software architecture
of UniTrack.

Its purpose is to establish the system structure,
component responsibilities, dependency boundaries,
persistence strategy, authentication mechanisms,
security policies, and deployment topology.

The architecture provides a technical foundation for
implementing the approved functional requirements,
non-functional requirements, business rules, use cases,
and database design.

### 1.2. Scope

The architecture applies to the Minimum Viable Product.

It covers:

- Client-server communication.
- Modular backend organization.
- Frontend application structure.
- Database access and transaction management.
- Authentication and authorization.
- Application configuration and security.
- Development and production deployment topology.
- Architectural testing strategy.

Detailed REST API contracts are specified separately
in the API Design document.

Detailed user interface design is outside the scope
of this document.

### 1.3. Related Specifications

- [Project Overview](../planning/project-overview.md)
- [Software Requirements](../planning/requirements.md)
- [Business Rules](../planning/business-rules.md)
- [Use Case Model](use-cases.md)
- [Database Design](database-design.md)

## 2. Architectural Drivers

### 2.1. Functional Drivers

The architecture shall support the six established
functional modules:

1. User Management.
2. Academic Management.
3. Assessment Management.
4. Performance Analysis.
5. Academic Calendar.
6. Academic Dashboard.

The system shall preserve the behavior defined by
the 34 approved use cases.

### 2.2. Quality Drivers

The principal architectural quality drivers are:

- Security and resource isolation.
- Academic data integrity.
- Transactional consistency.
- Academic calculation precision.
- Maintainability and modularity.
- Testability.
- Reproducible execution.
- Responsive web interaction.
- Appropriate performance for the MVP workload.

### 2.3. Design Constraints

The initial project shall use a React frontend,
Python FastAPI backend, PostgreSQL database,
and Docker-based execution environment.

The application shall remain independent of external
university systems and third-party identity providers.

Infrastructure and architectural complexity shall
remain proportional to the approved MVP scope.

## 3. Architectural Style

### 3.1. Client-Server Architecture

UniTrack uses a client-server architecture.

The frontend runs as a browser-based single page
application and communicates with the backend
through an HTTP JSON REST API.

The backend manages application behavior and
persistent data access.

The frontend shall not connect directly to PostgreSQL.

### 3.2. Modular Monolith

The backend is implemented as a single deployable
application organized into functional modules.

Modules represent logical responsibility boundaries,
not independently deployed network services.

Internal module communication shall use application
interfaces and Python function calls rather than
internal HTTP requests.

Microservices, distributed event processing,
and message brokers are not required by the MVP.

### 3.3. Layered Responsibility Model

The backend separates:

- API presentation.
- Application services.
- Pure domain logic.
- Persistence and data access.
- Database infrastructure.

Application services may depend on both domain
logic and persistence interfaces.

Pure domain calculations shall remain independent
of FastAPI and SQLAlchemy.

### 3.4. System Architecture Diagram

![System Architecture](../diagrams/architecture/system-architecture.svg)

[PlantUML source](../diagrams/architecture/system-architecture.puml)

## 4. Technology Stack

### 4.1. Backend

| Technology | Responsibility |
|---|---|
| Python | Backend implementation language. |
| FastAPI | HTTP REST API framework. |
| Pydantic | Request and response data validation. |
| Pydantic Settings | Environment configuration. |
| SQLAlchemy | Relational persistence and queries. |
| Psycopg 3 | PostgreSQL database driver. |
| Alembic | Database migration management. |
| argon2-cffi | Password hashing and verification. |
| Pytest | Backend automated testing. |
| HTTPX | HTTP and API testing. |
| Ruff | Formatting and static analysis. |
| Uvicorn | ASGI application server. |

### 4.2. Frontend

| Technology | Responsibility |
|---|---|
| React | Component-based user interface. |
| TypeScript | Statically typed frontend development. |
| Vite | Development server and production build. |
| React Router | Application navigation. |
| TanStack Query | Server state and data synchronization. |
| Fetch API | HTTP communication. |
| React Hook Form | Form state management. |
| Zod | Client-side validation schemas. |
| CSS Modules | Component-scoped styling. |
| Vitest | Frontend unit testing. |
| React Testing Library | Component and interaction testing. |
| ESLint | Static code analysis. |
| Prettier | Code formatting. |
| Lucide React | Consistent application iconography. |

### 4.3. Infrastructure

| Technology | Responsibility |
|---|---|
| PostgreSQL | Relational data persistence. |
| Docker | Reproducible application containers. |
| Docker Compose | Local service orchestration. |
| Nginx | Static file serving and reverse proxy. |
| Git and GitHub | Version control and collaboration. |
| GitHub Actions | Continuous integration. |
| PlantUML | Architectural documentation. |
| OpenAPI | API contract documentation. |

Exact dependency versions shall be selected and
pinned during environment initialization.

## 5. Backend Architecture

### 5.1. API Layer

The API layer is responsible for:

- HTTP request handling.
- Request schema validation.
- Authentication dependency resolution.
- Application service invocation.
- Response serialization.
- Controlled error translation.

API routers shall not contain direct database queries
or independent academic calculation algorithms.

### 5.2. Application Service Layer

Application services coordinate use case execution.

Responsibilities include:

- Resource ownership verification.
- Application-level validation.
- Domain rule invocation.
- Transaction boundary coordination.
- Database lock acquisition through repositories.
- Persistence operation orchestration.
- Domain error generation.

Services shall preserve the transaction protocols
defined in the Database Design document.

### 5.3. Domain Layer

Pure domain logic includes:

- Assessment weight calculations.
- Current and final weighted averages.
- Required passing grade estimation.
- Passing feasibility determination.
- Academic status calculation.
- Decimal precision and rounding policies.

Domain calculations shall operate on explicit input
values and return deterministic results.

They shall not depend on HTTP request objects,
database connections, or frontend state.

### 5.4. Persistence Layer

The persistence layer contains:

- SQLAlchemy ORM models.
- Repository functions or classes.
- Parameterized database queries.
- Relationship retrieval.
- Explicit locking operations.
- Session and engine infrastructure.

Repositories may flush pending changes when required.

They shall not independently commit application
transactions.

### 5.5. Backend Component Diagram

![Backend Components](../diagrams/architecture/backend-components.svg)

[PlantUML source](../diagrams/architecture/backend-components.puml)

## 6. Functional Backend Modules

### 6.1. Module Catalog

| ID | Module | Package | Use Cases |
|---|---|---|---|
| MOD-001 | User Management | users | UC-001 to UC-005 |
| MOD-002 | Academic Management | academic | UC-006 to UC-018 |
| MOD-003 | Assessment Management | assessments | UC-019 to UC-024 |
| MOD-004 | Performance Analysis | performance | UC-025, UC-026 |
| MOD-005 | Academic Calendar | calendar | UC-027 to UC-032 |
| MOD-006 | Academic Dashboard | dashboard | UC-033, UC-034 |

### 6.2. User Management

The module manages:

- User registration.
- Password verification.
- Session creation and validation.
- Session expiration and revocation.
- Supported profile operations.

Primary persistence relations:

- users
- user_sessions

### 6.3. Academic Management

The module manages:

- Academic periods.
- Active period selection.
- Historical academic information.
- Courses.
- Course grading configurations.
- Optional course customization.

Primary persistence relations:

- academic_periods
- courses

### 6.4. Assessment Management

The module manages:

- Assessment creation and modification.
- Assessment deletion.
- Assessment weight validation.
- Grade management.
- Assessment scheduling.

Primary persistence relation:

- assessments

Course-specific validation shall use the associated
course configuration.

### 6.5. Performance Analysis

The module provides academic calculation capabilities
and authorized performance consultation.

It consumes course grading parameters and assessment
source data.

It shall not maintain a separate authoritative
performance persistence relation.

### 6.6. Academic Calendar

The module combines scheduled assessments and
optional custom academic events.

Primary owned persistence relation:

- calendar_events

Scheduled assessments shall be retrieved from their
authoritative assessment records.

### 6.7. Academic Dashboard

The module consolidates information associated with
the active academic period.

It consumes academic source data and the calculation
capabilities of Performance Analysis.

It shall not maintain a separate dashboard table.

### 6.8. Module Dependency Policy

Modules shall avoid circular dependencies.

Assessment Management may consume academic resource
and grading configuration information.

Performance Analysis may consume academic and
assessment source data.

Academic Calendar may consume scheduled assessment data.

Academic Dashboard may consume academic data and
performance calculation capabilities.

Management modules shall not call dashboard or calendar
services to maintain duplicated derived records.

## 7. Backend Project Organization

The planned backend organization is:

    backend/
      app/
        main.py
        api/
          router.py
          dependencies.py
        core/
          config.py
          security.py
          exceptions.py
          error_handlers.py
          logging.py
        db/
          base.py
          engine.py
          session.py
          models.py
        modules/
          users/
          academic/
          assessments/
          performance/
          calendar/
          dashboard/
      migrations/
        versions/
      tests/
        unit/
        integration/
        api/
      alembic.ini
      pyproject.toml
      Dockerfile
      .dockerignore

Functional modules may contain:

- router.py
- schemas.py
- models.py
- repository.py
- service.py
- domain.py
- calculations.py

Files shall be introduced according to their actual
responsibilities.

Not every module requires every file type.

The Performance Analysis and Academic Dashboard
modules do not require independent ORM entities.

ORM models and public API schemas shall remain distinct.

Sensitive persistence attributes shall never be
automatically exposed through API response schemas.

The project organization shall support independent
testing of domain calculations, application services,
persistence operations, and HTTP endpoints.

## 8. Database Access Architecture

### 8.1. Persistence Technology

The backend shall use SQLAlchemy 2.x with the
Psycopg 3 PostgreSQL driver.

The initial implementation shall use synchronous
database access.

FastAPI endpoints performing synchronous database
operations shall use an appropriate synchronous
execution model.

Blocking database operations shall not execute
directly inside asynchronous event-loop code.

### 8.2. Database Engine and Connection Pool

Each backend process shall maintain its own
SQLAlchemy engine and connection pool.

The initial connection pool configuration is:

| Parameter | Initial Value |
|---|---|
| pool_size | 5 |
| max_overflow | 5 |
| pool_timeout | 30 seconds |
| pool_pre_ping | True |
| Transaction isolation | READ COMMITTED |

These values represent an initial development
configuration rather than a verified production
performance configuration.

Connection limits shall be evaluated against the
number of backend processes and available database
resources.

### 8.3. ORM Session Lifecycle

Database sessions shall be associated with individual
application units of work.

Sessions shall not be shared between concurrent requests.

The application shall ensure that:

- Sessions are created when required.
- Transactions have explicit ownership.
- Failed transactions are rolled back.
- Sessions are closed after use.
- Connections are returned to the connection pool.

Authentication sessions and SQLAlchemy ORM sessions
represent different architectural concepts.

Authentication session maintenance may use a separate
short-lived database unit of work.

### 8.4. Transaction Ownership

Application services shall define transaction
boundaries for business operations.

Repositories shall not independently commit
application transactions.

A successful mutation response shall only be returned
after its database transaction has been committed.

The application shall coordinate transaction initiation
with SQLAlchemy automatic transaction behavior.

Nested or conflicting transaction management shall
be avoided.

### 8.5. Academic Concurrency

The backend shall implement the locking protocols
defined in the Database Design document.

The established lock hierarchy is:

    User
      Academic Period
        Course
          Assessment

Operations shall acquire only the locks required by
their corresponding transaction protocol.

The associated academic period and course locks
shall coordinate assessment mutations and grading
configuration changes.

Current source data shall be retrieved after acquiring
the corresponding synchronization locks.

### 8.6. Consistent Academic Reads

Academic calculations shall use a consistent version
of the required source information.

Single-statement retrieval should be preferred
when practical.

A dedicated REPEATABLE READ read-only transaction
may be used when multiple statements require
a stable database snapshot.

The isolation level shall be configured before the
corresponding transaction begins.

### 8.7. Database Migrations

Alembic shall be the authoritative mechanism
for database schema evolution.

Migration definitions shall preserve:

- Table and column definitions.
- Named constraints.
- Referential integrity.
- Partial indexes.
- Trigger functions.
- Technical authentication persistence.

The reference SQL schema shall remain a design
and documentation artifact.

It shall not be independently executed alongside
the authoritative migration history.

## 9. Frontend Architecture

### 9.1. Single Page Application

The frontend shall be implemented as a React
Single Page Application using TypeScript.

Vite shall provide the initial development and
production build environment.

The frontend shall communicate exclusively with
the backend REST API.

### 9.2. Presentation Responsibilities

The frontend is responsible for:

- Application navigation.
- Public and protected page presentation.
- Academic information visualization.
- Form interactions and preliminary validation.
- Loading, empty, and error states.
- Authentication state presentation.
- Accessible and responsive user interactions.

The frontend shall not replace authoritative
backend business validation.

### 9.3. Feature Organization

| Feature | Responsibility |
|---|---|
| auth | Registration, login, logout, and authentication state. |
| profile | Supported personal profile operations. |
| academic-periods | Academic period management. |
| courses | Course management and detailed consultation. |
| assessments | Assessment, grade, and scheduling management. |
| performance | Academic performance presentation. |
| calendar | Academic calendar and custom events. |
| dashboard | Active period academic overview. |

Frontend features represent presentation boundaries
and do not need to correspond exactly to backend
module boundaries.

### 9.4. Shared Presentation Components

Reusable presentation components shall include:

- Buttons and input controls.
- Form fields and validation messages.
- Dialogs and confirmation components.
- Loading indicators.
- Empty state components.
- Error feedback components.
- Navigation and layout elements.

Detailed visual specifications shall be established
during user interface design.

### 9.5. Frontend State Management

The architecture distinguishes between:

| State Category | Mechanism |
|---|---|
| Server state | TanStack Query |
| Local interface state | React state |
| Shared client state | React Context when required |
| Form state | React Hook Form |
| Form validation | Zod |

Server state shall not be unnecessarily duplicated
within independent global client stores.

Persistent academic information remains authoritative
in PostgreSQL through the backend API.

### 9.6. Server State Synchronization

Successful mutations shall invalidate or update
the affected server-state queries.

Query keys shall incorporate the relevant resource
and authenticated user context.

| Mutation | Affected Query Groups |
|---|---|
| Create academic period | Period list |
| Activate academic period | Period list, active context, dashboard |
| Create or update course | Course list, course details, dashboard |
| Modify grading parameters | Course details, performance, dashboard |
| Create or update assessment | Assessments, course details, performance, calendar, dashboard |
| Manage assessment grade | Assessments, course details, performance, dashboard |
| Schedule assessment | Assessments, calendar, upcoming assessments, dashboard |
| Delete academic period | Period list and dependent academic queries |
| Delete course | Course list and dependent academic queries |
| Modify custom event | Custom events and calendar |

Private query results shall not be persisted in
localStorage or IndexedDB during the MVP.

### 9.7. Academic Value Presentation

The frontend shall preserve the distinction between
missing values and numerical zero.

Academic indicators shall be obtained from the backend.

The frontend shall not determine official academic
status from rounded display values.

Academic numeric values shall use decimal string
representations in JSON requests and responses.

The frontend shall normalize user input without
replacing authoritative backend decimal validation
or academic calculations.

Detailed numeric representation conventions are
defined in the REST API Design document.

### 9.8. Frontend Component Diagram

![Frontend Components](../diagrams/architecture/frontend-components.svg)

[PlantUML source](../diagrams/architecture/frontend-components.puml)

## 10. Frontend Project Organization

The planned frontend organization is:

    frontend/
      public/
      src/
        main.tsx
        app/
          App.tsx
          router.tsx
          providers.tsx
          queryClient.ts
        assets/
        components/
          ui/
          forms/
          feedback/
        layouts/
          PublicLayout.tsx
          AppLayout.tsx
        features/
          auth/
          profile/
          academic-periods/
          courses/
          assessments/
          performance/
          calendar/
          dashboard/
        lib/
          api/
            client.ts
            errors.ts
          dates.ts
          formatting.ts
        hooks/
        types/
        styles/
        test/
      index.html
      package.json
      package-lock.json
      tsconfig.json
      vite.config.ts
      Dockerfile
      .dockerignore

Individual features may contain API functions,
components, hooks, pages, validation schemas,
and TypeScript types.

Directories and abstractions shall be introduced
according to actual implementation needs.

Shared components shall not contain unnecessary
feature-specific business behavior.

## 11. Application Navigation

### 11.1. Preliminary Route Catalog

| Route | Access | Responsibility |
|---|---|---|
| / | Public | Landing page |
| /login | Public | User authentication |
| /register | Public | Account registration |
| /app/dashboard | Protected | Academic dashboard |
| /app/periods | Protected | Academic period management |
| /app/periods/:periodId/courses | Protected | Period course management |
| /app/courses/:courseId | Protected | Course details and assessment management |
| /app/calendar | Protected | Academic calendar |
| /app/profile | Protected / Should | Personal profile |

The route catalog represents an initial navigation
structure.

Detailed navigation and interface workflows shall be
specified during user interface design.

### 11.2. Protected Routes

Protected frontend routes shall verify the current
authentication state before displaying private content.

The authentication state shall distinguish between:

- Unknown or loading.
- Authenticated.
- Unauthenticated.

Protected information shall not be displayed while
authentication remains unverified.

Frontend route protection is a presentation mechanism
and shall not replace backend authorization.

### 11.3. Active Academic Context

The active academic period shall remain authoritative
in the backend.

The frontend shall retrieve the selected academic
context rather than maintaining an independent
persistent selection.

Users may consult historical periods without
automatically changing the active academic period.

## 12. Authentication Architecture

### 12.1. Authentication Strategy

UniTrack shall use opaque server-side authentication
sessions persisted in PostgreSQL.

Authentication credentials shall be transported
through protected HTTP cookies.

JWT access tokens, refresh tokens, external identity
providers, and OAuth integrations are outside
the initial authentication architecture.

### 12.2. Password Storage

User passwords shall be hashed using Argon2id.

The initial password hashing configuration is:

| Parameter | Value |
|---|---|
| Memory cost | 19456 KiB |
| Time cost | 2 |
| Parallelism | 1 |

These parameters shall be evaluated during
implementation and performance verification.

Password salts shall be generated by the hashing
library.

Plaintext passwords shall never be persisted.

The authentication service shall support password
rehashing when configured security parameters change.

### 12.3. Password Policy

| Condition | Policy |
|---|---|
| Minimum length | 15 characters |
| Maximum length | 128 characters |
| Whitespace | Permitted |
| Mandatory character categories | Not required |
| Silent truncation | Prohibited |

Passwords shall not be silently trimmed or converted
to lowercase.

Password validation shall occur before hashing.

### 12.4. Session Token Generation

Session tokens shall be generated using a
cryptographically secure random number generator.

Each token shall contain at least 256 bits of
random input entropy.

The initial implementation may use:

    secrets.token_urlsafe(32)

Only the SHA-256 hash of the token shall be
persisted in PostgreSQL.

Raw session tokens shall not be stored in the
database or application logs.

A new session credential shall be generated following
successful authentication.

### 12.5. Session Validity

The initial configurable session policy is:

| Parameter | Value |
|---|---|
| Absolute session lifetime | 24 hours |
| Maximum inactivity | 60 minutes |
| Activity update interval | 5 minutes |
| Indefinite renewal | Not supported |
| Concurrent device sessions | Permitted |
| Explicit logout | Current session revocation |

A session is valid only when:

- Its token hash identifies an existing session.
- Its absolute expiration has not been reached.
- Its inactivity limit has not been reached.
- Its revoked_at attribute is null.
- Its associated user exists.

Session validity shall be enforced by the backend,
independently of the browser cookie expiration.

Activity updates shall not extend absolute expiration.

### 12.6. Activity Tracking

Session activity shall be recorded through
last_seen_at.

Activity updates shall be rate-limited to avoid
unnecessary database writes.

Conditional updates shall prevent:

- Reactivation of revoked sessions.
- Updates to expired sessions.
- Regression of the last activity timestamp.
- Unnecessary concurrent activity writes.

The inactivity policy is based on recorded activity.

Activity throttling may cause expiration to occur
up to approximately one update interval before
the inactivity limit measured from the most recent
actual request.

### 12.7. Production Cookie Policy

| Cookie Property | Value |
|---|---|
| Name | __Host-unitrack_session |
| HttpOnly | True |
| Secure | True |
| SameSite | Strict |
| Path | / |
| Domain | Not specified |
| Max-Age | 86400 seconds |

Authentication credentials shall not be accessible
through JavaScript application state.

Session tokens shall not be persisted in localStorage,
sessionStorage, or IndexedDB.

### 12.8. Development Cookie Policy

Local HTTP development may use:

| Cookie Property | Value |
|---|---|
| Name | unitrack_session |
| HttpOnly | True |
| Secure | False |
| SameSite | Strict |
| Path | / |

The insecure transport exception shall be restricted
to explicitly configured local development environments.

Production startup configuration shall reject
insecure session cookie settings.

### 12.9. Account Registration

Account registration shall:

1. Validate the submitted registration information.
2. Normalize the email address.
3. Validate the password policy.
4. Generate the secure password hash.
5. Persist the account transactionally.
6. Confirm registration after successful commit.

Successful registration shall not automatically
establish an authenticated session.

Email uniqueness shall be enforced by PostgreSQL.

### 12.10. Login

The authentication service shall:

1. Validate the request security conditions.
2. Apply authentication attempt restrictions.
3. Normalize the submitted email address.
4. Retrieve the corresponding account information.
5. Verify the supplied password.
6. Generate a new random session token.
7. Persist the session token hash and metadata.
8. Commit the authentication session.
9. Return the protected session cookie.

Invalid credentials shall produce a generic
authentication failure response.

Authentication shall not reveal whether a failed
login corresponds to an existing account.

### 12.11. Protected Requests

Protected requests shall:

1. Retrieve the authentication cookie.
2. Validate the token representation.
3. Calculate its SHA-256 hash.
4. Retrieve the corresponding persisted session.
5. Evaluate expiration, inactivity, and revocation.
6. Resolve the authenticated user identity.
7. Apply resource authorization.
8. Execute the requested application operation.

Invalid or expired sessions shall not grant
access to protected application functionality.

### 12.12. Logout and Revocation

Logout shall revoke the current persisted session.

The server shall expire the corresponding
authentication cookie after confirming revocation.

Subsequent requests using the revoked credential
shall be rejected.

Logout shall not automatically cancel operations
that were already authorized and executing.

The frontend shall cancel outstanding private
queries and clear private application state.

If remote revocation cannot be confirmed,
the frontend shall not claim that the server-side
session was successfully terminated.

### 12.13. Authentication State Recovery

The frontend shall verify the authentication state
when the application is initialized or reloaded.

A dedicated authentication state endpoint shall
return the supported identity information for
a valid session.

The authentication state recovery endpoint is:

    GET /api/v1/auth/session

This operation is identified as API-004 in the
REST API Design specification.

Authentication state recovery is a mandatory
technical capability independent of optional
profile management functionality.

### 12.14. Authentication State Isolation

Private query data shall be cleared when:

- The current user logs out.
- The current session becomes invalid.
- The authenticated identity changes.

Outstanding requests associated with a previous
authentication context shall not populate the
private cache of a subsequent user session.

### 12.15. Authentication Sequence Diagram

![Authentication Lifecycle](../diagrams/architecture/authentication.svg)

[PlantUML source](../diagrams/architecture/authentication.puml)

### 12.16. Session Persistence

Authentication session metadata shall be stored
in the user_sessions technical relation.

The relation is specified in the Database Design
document and the PostgreSQL reference schema.

A user may have multiple independent sessions.

Session records shall not contain plaintext
passwords or raw session tokens.

Expired and revoked sessions may be removed
through an explicit maintenance operation after
the configured retention period.

The initial retention period is seven days.

Session validity shall not depend on maintenance
tasks being executed successfully.

## 13. Authorization Architecture

### 13.1. Authorization Model

The MVP uses authenticated ownership-based
authorization.

Distinct administrative roles and general-purpose
role-based access control are not required.

The Visitor and Student actors represent public
and authenticated interaction contexts.

### 13.2. Authenticated Identity

Protected operations shall obtain the acting
user identifier exclusively from validated
authentication session information.

Client-supplied user identifiers shall not
establish authorization.

### 13.3. Resource Ownership

Resource ownership shall follow the database
relationships:

    User
      Academic Period
        Course
          Assessment

Custom academic events belong directly to users.

The backend shall verify ownership before
returning or modifying protected information.

Ownership verification shall also apply to
resource collections, derived academic indicators,
calendar results, and dashboard information.

### 13.4. Protected Resource Responses

The response policy established in the
REST API Design specification is:

| Condition | HTTP Status |
|---|---|
| Missing or invalid authentication | 401 |
| Rejected request security policy | 403 |
| Missing or inaccessible resource | 404 |
| Business state conflict | 409 |
| Request validation failure | 422 |

A resource belonging to another user shall not
be distinguishable from a nonexistent resource
through ordinary resource access responses.

Controlled error responses shall follow
RFC 9457 Problem Details using stable
application-specific error codes.

Detailed response contracts are specified in
the [REST API Design](api-design.md) document.

### 13.5. Editable Attribute Restrictions

Request schemas shall explicitly identify
the attributes that clients may modify.

The application shall reject unauthorized
modification of:

- Primary identifiers.
- Ownership identifiers.
- Existing parent relationships.
- Password hashes.
- Session token hashes.
- Lifecycle timestamps.
- Session revocation metadata.

Academic period activation shall use a dedicated
application operation.

Generic period update requests shall not directly
modify is_active.

### 13.6. Database Access Permissions

Ordinary application users shall not receive
direct PostgreSQL access.

Application-level authorization shall remain
mandatory even when database foreign key
relationships are valid.

The initial architecture does not rely on
PostgreSQL Row-Level Security as the primary
user authorization mechanism.

## 14. Application Security

### 14.1. Same-Origin Communication

The browser application and API shall use
a common public origin.

Development requests shall use the Vite
development proxy.

Production requests shall use the reverse proxy.

The frontend shall use relative API URLs.

Permissive cross-origin access shall not be
enabled by default.

### 14.2. CSRF Protection

State-changing browser requests shall include:

- A valid Origin header matching APP_ORIGIN.
- The X-CSRF-Protection header with value 1.
- The required JSON content type when a
  request body is present.

The security policy applies to POST, PUT,
PATCH, and DELETE requests.

Registration, login, and logout requests are
included in this policy.

Missing, null, or unauthorized Origin values
shall cause state-changing requests to be rejected.

The custom header is not a secret authentication
credential.

It complements the same-origin policy,
restricted CORS configuration, and SameSite
cookie protection.

### 14.3. HTTP Method Safety

GET and HEAD requests shall not perform
user-requested business mutations.

Internal session activity tracking and
operational logging may occur as incidental
request-processing behavior.

These internal operations shall not modify
academic source information.

### 14.4. Authentication Attempt Restrictions

The initial configurable login restrictions are:

| Control | Initial Policy |
|---|---|
| Normalized account identity | 5 failed attempts per 15 minutes |
| Network origin | 30 login attempts per 15 minutes |
| Account registration | Additional origin-based restriction |
| Permanent account lockout | Not supported |

Attempt restrictions shall apply consistently
to existing and nonexistent account identities.

The authentication service should perform an
appropriate reference hash verification when
the submitted account does not exist.

A single-process development implementation
may use in-memory attempt counters.

A public multi-process or multi-instance
deployment shall use coordinated enforcement.

The production deployment shall not rely on
independent process-local counters.

### 14.5. Input Validation

The backend shall validate:

- Request data types and structure.
- Required attributes.
- Text length restrictions.
- Academic numeric precision.
- Calendar and timestamp information.
- Resource relationships.
- Business rule compatibility.

The application shall use parameterized
database queries.

Client-side validation shall not replace
backend validation.

### 14.6. Cross-Site Scripting Prevention

User-provided content shall be treated as
untrusted data.

The frontend shall render academic names,
descriptions, and event information as text
unless an explicitly approved safe rendering
mechanism is introduced.

Unnecessary raw HTML rendering shall be avoided.

Production security headers and a compatible
Content Security Policy shall be configured
during deployment preparation.

### 14.7. Sensitive Information

The application shall not expose:

- Plaintext passwords.
- Password hashes.
- Raw session tokens.
- Session token hashes.
- Database credentials.
- Internal stack traces.
- Unnecessary database implementation details.

Sensitive authentication information shall not
appear in public API response schemas.

### 14.8. Transport Security

Public production communication shall use HTTPS.

The backend shall trust forwarded connection
information only from explicitly configured
reverse proxy infrastructure.

Production credentials shall not be transmitted
over unencrypted public connections.

### 14.9. Error Handling

Expected validation and business rule failures
shall produce controlled application errors.

Unexpected failures shall be logged internally
without exposing sensitive implementation details.

An uncertain database commit outcome shall not
be presented as a confirmed rollback.

Detailed error codes and response structures
shall be defined during API design.

## 15. Configuration and Operational Logging

### 15.1. Environment Configuration

Application configuration shall be loaded
through validated environment settings.

The initial configuration catalog includes:

| Setting | Responsibility |
|---|---|
| APP_ENV | Application environment |
| DATABASE_URL | PostgreSQL connection configuration |
| APP_ORIGIN | Authorized browser origin |
| APP_TIMEZONE | Presentation timezone |
| SESSION_COOKIE_NAME | Session cookie name |
| SESSION_COOKIE_SECURE | Secure cookie policy |
| SESSION_MAX_AGE_SECONDS | Absolute session lifetime |
| SESSION_IDLE_TIMEOUT_SECONDS | Session inactivity limit |
| SESSION_TOUCH_INTERVAL_SECONDS | Activity update interval |
| SESSION_RETENTION_SECONDS | Invalid session retention |
| LOG_LEVEL | Operational logging level |

The default academic presentation timezone
shall be America/Santiago.

Additional pool, security, and infrastructure
settings may be introduced during implementation.

### 15.2. Configuration Validation

The application shall validate required
configuration during startup.

Invalid production security configurations
shall prevent normal application startup.

Development settings shall not be silently
accepted as production security settings.

### 15.3. Secret Management

Real credentials shall not be committed to
the public project repository.

The repository shall provide an .env.example
file containing documented example values.

Local .env files containing actual credentials
shall be excluded from version control.

Production secrets shall be provided through
the selected deployment environment.

### 15.4. Operational Logging

Operational logs may include:

- Request identifiers.
- HTTP methods and route templates.
- Response status codes.
- Request durations.
- Controlled application error identifiers.
- Database connectivity failures.
- Application startup and shutdown events.

Logs shall not contain passwords, session
credentials, database connection secrets,
or complete sensitive request bodies.

Operational logging does not constitute a
complete academic auditing system.

## 16. Deployment Architecture

### 16.1. Development Environment

The initial development environment shall
use Docker Compose.

| Service | Responsibility | Internal Port |
|---|---|---|
| frontend | Vite development server | 5173 |
| backend | FastAPI and Uvicorn | 8000 |
| db | PostgreSQL | 5432 |

The initial browser entry point is:

    http://localhost:5173

The Vite development server shall forward
/api requests to the backend service.

The backend shall access PostgreSQL through
the internal container network.

### 16.2. Persistent Database Storage

PostgreSQL shall use a persistent Docker volume.

The proposed development volume name is:

    postgres_data

Ordinary container recreation shall not
remove the persisted academic database.

A Docker volume is not a substitute for a
database backup strategy.

### 16.3. Production Environment

The production frontend shall consist of
compiled static React assets.

Nginx or an equivalent reverse proxy shall:

- Serve frontend static resources.
- Support SPA route navigation.
- Forward /api requests to FastAPI.
- Participate in secure public traffic handling.
- Apply the configured security policies.

The public application shall use a single
HTTPS origin.

FastAPI and PostgreSQL shall not require
direct public network exposure.

### 16.4. Database Roles

The proposed database identities are:

| Role | Responsibility |
|---|---|
| unitrack_migrator | Database schema migrations |
| unitrack_app | Ordinary application database operations |

The application database role shall use
least-privilege permissions.

The ordinary backend process shall not run
using PostgreSQL superuser credentials.

Database role creation, object ownership,
and explicit permission definitions shall
be established during environment setup.

### 16.5. Production Readiness Conditions

Public deployment requires additional
verification of:

- HTTPS configuration.
- Production cookie security.
- Reverse proxy trust configuration.
- Coordinated authentication attempt limits.
- Database role permissions.
- Database backup and recovery.
- Dependency security.
- Application resource limits.
- Production error and logging policies.

The initial architectural specification
does not constitute production security
certification.

### 16.6. Deployment Diagram

![Deployment Architecture](../diagrams/architecture/deployment.svg)

[PlantUML source](../diagrams/architecture/deployment.puml)

## 17. Testing Architecture

### 17.1. Testing Levels

| Testing Level | Primary Scope | Tools |
|---|---|---|
| Domain unit tests | Pure academic rules and calculations | Pytest |
| Service tests | Application validation and coordination | Pytest |
| Persistence integration tests | PostgreSQL queries and constraints | Pytest, PostgreSQL |
| Concurrency tests | Transaction and locking protocols | Pytest, independent connections |
| API tests | HTTP contracts, authentication, authorization | Pytest, HTTPX |
| Frontend unit tests | Client utilities and isolated logic | Vitest |
| Frontend component tests | Forms, rendering, and interactions | React Testing Library |
| Continuous integration | Automated project verification | GitHub Actions |

### 17.2. Domain Testing

Academic calculation tests shall execute
without requiring a running web server
or database connection.

Tests shall cover normal calculations,
boundary values, missing grades, incomplete
assessment planning, and passing feasibility.

The established NFR-021 coverage target
shall apply to the academic calculation logic.

Code coverage shall supplement rather than
replace meaningful scenario verification.

### 17.3. PostgreSQL Integration Testing

Database-specific behavior shall be tested
against PostgreSQL.

SQLite shall not replace PostgreSQL when
verifying:

- Physical database constraints.
- Partial unique indexes.
- Referential actions.
- NUMERIC storage behavior.
- Transaction isolation.
- Row-level locking.
- Database triggers.

Tests shall use isolated test database
resources.

### 17.4. Security Verification

Security verification shall include:

- Invalid login credentials.
- Authentication attempt restrictions.
- Expired and revoked sessions.
- Session token reuse after logout.
- Missing authentication cookies.
- Cross-user resource access.
- Unauthorized attribute modifications.
- Invalid or missing CSRF protection.
- Private client cache isolation.
- Sensitive response field exclusion.

### 17.5. Continuous Integration

The initial continuous integration strategy
shall verify:

- Backend formatting and static analysis.
- Backend automated tests.
- Frontend formatting and static analysis.
- TypeScript type checking.
- Frontend automated tests.
- Successful production frontend compilation.
- Database migration compatibility.

Workflow definitions shall be introduced
during implementation planning and environment
configuration.

## 18. Architectural Decisions

The following decisions establish the
initial architectural baseline.

| ID | Decision | Rationale |
|---|---|---|
| ADR-001 | Client-server modular monolith | Maintainable architecture without distributed system complexity. |
| ADR-002 | Feature-oriented backend modules | Align software responsibilities with functional capabilities. |
| ADR-003 | Independent academic domain logic | Improve testability and isolate mathematical rules. |
| ADR-004 | Synchronous SQLAlchemy persistence | Simplify database and transaction management. |
| ADR-005 | Application-owned transaction boundaries | Preserve atomic business operations. |
| ADR-006 | React SPA with TypeScript | Support maintainable interactive web interfaces. |
| ADR-007 | TanStack Query for server state | Avoid unnecessary duplicated client data stores. |
| ADR-008 | Fetch API with shared client abstraction | Centralize HTTP communication without unnecessary dependencies. |
| ADR-009 | CSS Modules | Maintain component-scoped custom styles. |
| ADR-010 | PostgreSQL-backed opaque sessions | Support immediate server-side session revocation. |
| ADR-011 | Protected HttpOnly session cookies | Avoid exposing authentication credentials to JavaScript. |
| ADR-012 | Same-origin API communication | Simplify deployment and browser security. |
| ADR-013 | Origin and custom-header CSRF protection | Protect cookie-authenticated browser mutations. |
| ADR-014 | Ownership-based authorization | Match the approved single-user academic resource model. |
| ADR-015 | Docker Compose development environment | Support reproducible local execution. |
| ADR-016 | Nginx production reverse proxy | Serve static assets and unify the public application origin. |
| ADR-017 | Alembic-managed schema evolution | Preserve reproducible and versioned database changes. |
| ADR-018 | PostgreSQL integration testing | Verify actual database-specific behavior. |
| ADR-019 | Separate migration and application roles | Reduce ordinary application database privileges. |
| ADR-020 | No persistent derived academic indicators | Preserve a single authoritative source of academic data. |

Architectural decisions may evolve when
implementation evidence or approved requirement
changes justify a revision.

Decision identifiers are documentation references
and are not application data.

## 19. Architectural Traceability

### 19.1. Functional Traceability

| Module | Use Cases | Architectural Components |
|---|---|---|
| MOD-001 | UC-001 to UC-005 | Authentication and user services, user repository, session repository |
| MOD-002 | UC-006 to UC-018 | Academic services, period and course repositories |
| MOD-003 | UC-019 to UC-024 | Assessment services, academic validation, assessment repository |
| MOD-004 | UC-025, UC-026 | Academic calculation functions and performance services |
| MOD-005 | UC-027 to UC-032 | Calendar services, scheduled assessment queries, event repository |
| MOD-006 | UC-033, UC-034 | Dashboard services and academic performance capabilities |

Detailed endpoint-level traceability shall
be established in the API Design document.

### 19.2. Architectural Quality Traceability

| Requirement | Architectural Contribution |
|---|---|
| NFR-001 | Argon2id password hashing and restricted sensitive data exposure. |
| NFR-002 | Persistent sessions, expiration, revocation, and authentication attempt restrictions. |
| NFR-003 | Authenticated ownership-based authorization. |
| NFR-004 | Input validation, parameterized queries, CSRF protection, and safe rendering. |
| NFR-005 | Environment-based secret configuration. |
| NFR-006 | HTTPS production deployment and protected cookies. |
| NFR-007 | Repository and database integrity boundaries. |
| NFR-008 | Application-owned transactions and established locking protocols. |
| NFR-009 | Framework-independent decimal academic calculations. |
| NFR-010 | PostgreSQL persistence and persistent database storage. |
| NFR-011 | Indexed queries, connection pooling, and planned performance verification. |
| NFR-012 | Efficient dashboard aggregation and consistent academic reads. |
| NFR-013 | Shared frontend components and interaction conventions. |
| NFR-014 | Responsive React presentation architecture. |
| NFR-015 | Accessible shared interface components and form interactions. |
| NFR-016 | Controlled application errors and reusable frontend feedback. |
| NFR-017 | Modular monolith and layered responsibility separation. |
| NFR-018 | Static analysis, formatting, and source organization. |
| NFR-019 | Docker Compose and versioned database migrations. |
| NFR-020 | Standards-based browser application architecture. |
| NFR-021 | Automated testing and continuous integration. |
| NFR-022 | Architecture diagrams, technical documentation, and OpenAPI specification. |

Traceability represents planned architectural
support rather than verified requirement compliance.

## 20. Architectural Verification Scenarios

| ID | Scenario | Expected Result |
|---|---|---|
| ARC-TC-001 | Execute academic calculations without FastAPI | Domain logic operates independently. |
| ARC-TC-002 | Execute academic calculations without PostgreSQL | Pure calculations remain testable. |
| ARC-TC-003 | Submit a protected request without a session | Access is rejected. |
| ARC-TC-004 | Submit a request using an expired session | Access is rejected. |
| ARC-TC-005 | Submit a request after the inactivity limit | Access is rejected. |
| ARC-TC-006 | Reuse a revoked session credential | Access is rejected. |
| ARC-TC-007 | Restart the backend with a valid persisted session | The session remains valid according to its policy. |
| ARC-TC-008 | Access another user's academic resource | Resource access is rejected. |
| ARC-TC-009 | Attempt to modify a resource ownership identifier | Request validation rejects the operation. |
| ARC-TC-010 | Submit a mutation without the required CSRF header | Request is rejected. |
| ARC-TC-011 | Submit a mutation from an unauthorized Origin | Request is rejected. |
| ARC-TC-012 | Exceed authentication attempt restrictions | Further attempts are temporarily restricted. |
| ARC-TC-013 | Inspect a public user response | Sensitive authentication attributes are absent. |
| ARC-TC-014 | Change authenticated identity | Previous private client data is cleared. |
| ARC-TC-015 | Register a grade successfully | Affected academic queries are refreshed. |
| ARC-TC-016 | Fail during an academic mutation | Uncommitted database changes are rolled back. |
| ARC-TC-017 | Execute conflicting academic mutations concurrently | Established transaction protocols preserve integrity. |
| ARC-TC-018 | Recreate development application containers | Persisted database information remains available. |
| ARC-TC-019 | Apply migrations to an empty test database | The expected database schema is created. |
| ARC-TC-020 | Start production with insecure cookie configuration | Invalid configuration is rejected. |
| ARC-TC-021 | Inspect application logs after authentication | Sensitive credentials are absent. |
| ARC-TC-022 | Compile the production frontend | Static application assets are generated successfully. |
| ARC-TC-023 | Complete an outstanding query from a previous user session | Previous private data is not inserted into the new user's cache. |
| ARC-TC-024 | Fail to confirm remote logout | The frontend clears private data without claiming confirmed revocation. |

These scenarios represent planned architectural
verification cases.

They do not represent completed implementation
or successful automated test execution.

## 21. Architectural Limitations and Future Evolution

The initial architecture intentionally excludes:

- Independently deployed microservices.
- Distributed message processing.
- Real-time WebSocket communication.
- External identity providers.
- Institutional integrations.
- Advanced administrative roles.
- Dedicated distributed cache infrastructure.
- Comprehensive academic audit history.

Potential future architectural changes shall
be justified by approved requirements or
measured operational limitations.

The design shall not introduce distributed
infrastructure solely for anticipated
future scalability.

The public deployment environment and
operational security configuration remain
subject to subsequent implementation decisions.

## 22. Related Documentation

- [Project Overview](../planning/project-overview.md)
- [Software Requirements](../planning/requirements.md)
- [Business Rules](../planning/business-rules.md)
- [Use Case Model](use-cases.md)
- [Database Design](database-design.md)
- [PostgreSQL Reference Schema](database-schema.sql)
- [REST API Design](api-design.md)
- [User Interface and Experience Design](ui-design.md)
- [Design System](design-system.md)

### References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [FastAPI Bigger Applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/en/20/)
- [SQLAlchemy Session Basics](https://docs.sqlalchemy.org/en/20/orm/session_basics.html)
- [Alembic Documentation](https://alembic.sqlalchemy.org/)
- [React Documentation](https://react.dev/)
- [TanStack Query Documentation](https://tanstack.com/query/latest)
- [Vite Documentation](https://vite.dev/)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [OWASP CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
- [Docker Documentation](https://docs.docker.com/)
- [PlantUML Documentation](https://plantuml.com/)

## 23. Document Status

This document establishes the initial
software architecture specification of UniTrack.

The specification includes:

- Client-server modular monolith architecture.
- Backend responsibility layers.
- Six functional backend modules.
- Eight frontend features.
- Database access and transaction management.
- Frontend state management.
- Preliminary navigation structure.
- Persistent opaque authentication sessions.
- Protected cookie configuration.
- Ownership-based authorization.
- Application security policies.
- Development and production deployment topology.
- Architectural testing strategy.
- Twenty architectural decisions.
- Twenty-four preliminary verification scenarios.
- Functional and quality requirement traceability.

The architectural specification is complemented
by the REST API Design document and the
OpenAPI 3.1 reference contract.

The API specification defines thirty-seven
planned operations supporting the established
functional modules and use cases.

Exact dependency versions, environment
configuration, database migrations, application
implementation, and automated verification
remain pending.

**Architecture design status:** Initial specification complete.

**Authentication design status:** Initial specification complete.

**REST API design status:** Initial specification complete.

**Implementation status:** Not started.

**Verification status:** Pending.

**Project phase:** Phase 0 - Planning and Design.
