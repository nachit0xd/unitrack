
# UniTrack

UniTrack is a web-based academic management and performance
tracking platform designed for university students.

The platform aims to centralize academic information, simplify
the organization of courses and assessments, and provide tools
for monitoring academic performance throughout a student's
university journey.

## Project Overview

University students often need to manage multiple courses,
assessments, deadlines, and grades across different platforms
and tools.

UniTrack aims to address this problem by providing a centralized
environment where students can organize their academic
responsibilities, track their progress, and make informed
decisions about their academic performance.

## Objectives

- Centralize academic information in a single platform.
- Simplify the management of courses and assessments.
- Automate weighted grade calculations.
- Estimate the grades required to achieve academic goals.
- Support academic planning through a calendar.
- Provide meaningful academic performance indicators.
- Develop a modular, maintainable, and secure application.

## Planned Features

### Core MVP Features

- User registration and authentication.
- Academic period management.
- Course management.
- Assessment and grade tracking.
- Weighted average calculation.
- Required grade estimation.
- Academic performance dashboard.
- Academic calendar.

### Planned Optional Features

- User profile management.
- Custom course grading parameters.
- Custom academic calendar events.
- Academic credit registration.
- Course color customization.

## Technology Stack

### Frontend

- React
- TypeScript
- Vite
- React Router
- TanStack Query
- React Hook Form
- Zod
- CSS Modules
- Lucide React

### Backend

- Python
- FastAPI
- Pydantic
- Pydantic Settings
- SQLAlchemy
- Psycopg 3
- Alembic
- Argon2id

### Database

- PostgreSQL

### Infrastructure and Development Tools

- Docker
- Docker Compose
- Nginx
- Git
- GitHub
- GitHub Actions

### Testing and Code Quality

- Pytest
- HTTPX
- Vitest
- React Testing Library
- Ruff
- ESLint
- Prettier

### Design and Documentation

- PlantUML
- OpenAPI 3.1
- Figma

## Architecture

UniTrack will follow a client-server architecture consisting of
three main components:

- **Frontend:** A React-based web interface responsible for user
  interaction and data visualization.
- **Backend:** A modular FastAPI application responsible for
  business logic, authentication, validation, and API services.
- **Database:** A PostgreSQL relational database responsible for
  persistent data storage and integrity.

Communication between the frontend and backend will be handled
through a REST API.

Docker Compose will be used to provide a consistent and
reproducible development environment.

## Project Status

**Next phase: Development Environment Setup**

The Phase 0 review has been accepted, and the 53 implementation issues are organized in GitHub Projects. After [MS-00 closes](https://github.com/nachit0xd/unitrack/milestone/1), development starts with TASK-101 and TASK-102. Implementation has not started.

See the [development board](https://github.com/users/nachit0xd/projects/1), which requires access to the private project, the [issue backlog](https://github.com/nachit0xd/unitrack/issues), and the [milestones](https://github.com/nachit0xd/unitrack/milestones).

## Development Roadmap

- [x] Phase 0 - Planning and design
- [ ] Phase 1 - Development environment setup
- [ ] Phase 2 - Database implementation
- [ ] Phase 3 - Backend foundation and authentication
- [ ] Phase 4 - Academic management API
- [ ] Phase 5 - Frontend development
- [ ] Phase 6 - Integration and testing
- [ ] Phase 7 - Documentation and deployment

## Documentation

Project planning and technical design documentation is
maintained in the `docs/` directory.

### Planning

- [Project Overview](docs/planning/project-overview.md)
- [Software Requirements](docs/planning/requirements.md)
- [Business Rules](docs/planning/business-rules.md)
- [Development Roadmap](docs/planning/roadmap.md)
- [Development Workflow](docs/planning/development-workflow.md)
- [Phase 0 Review](docs/planning/phase-0-review.md)

### Technical Design

- [Use Cases](docs/design/use-cases.md)
- [Database Design](docs/design/database-design.md)
- [Software Architecture](docs/design/architecture.md)
- [REST API Design](docs/design/api-design.md)
- [OpenAPI Reference Contract](docs/design/openapi.yaml)

### Visual Documentation

- [System Diagrams](docs/diagrams/)
- [User Interface Wireframes](docs/wireframes/README.md)
- [Editable Figma Design](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design)
- [User Interface and Experience Design](docs/design/ui-design.md)
- [Design System](docs/design/design-system.md)
- [Design Tokens Reference](docs/design/design-tokens.css)

Documentation will be progressively completed and updated
throughout the development lifecycle.

## Project Purpose

UniTrack is a personal software engineering project developed
to apply and strengthen knowledge in:

- Full-stack web development.
- Software engineering.
- Relational database design.
- REST API development.
- Software architecture.
- Automated testing.
- Version control.
- Containerization and deployment.

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for more information.
