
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

## Backend Development

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run these
commands from the repository root:

```powershell
cd backend
uv python install 3.13
uv sync --locked
uv run --locked uvicorn app.main:app --reload
```

`GET http://127.0.0.1:8000/health` returns HTTP 200 and
`{"status":"ok"}` when the API process is responding. This endpoint can run
independently of PostgreSQL.

Run these checks from `backend/`:

```powershell
uv lock --check
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pytest
```

The backend targets Python 3.13, as recorded in `backend/.python-version`
and `backend/pyproject.toml`. Commit `backend/uv.lock` with any dependency
changes. Use `uv add` for runtime dependencies and `uv add --dev` for
development tools.

## Frontend Development

Use Node.js 24 and npm 11. The baseline uses Node.js 24.15.0 and
npm 11.12.1, recorded in `frontend/.node-version` and
`frontend/package.json`. From the repository root:

```sh
cd frontend
npm ci
npm run dev
```

Open the local URL printed by Vite (usually `http://localhost:5173`).
The home route shows UniTrack. An unknown route shows a Spanish fallback
with a link back to the home page.

Run these checks from `frontend/`:

```sh
npm run lint
npm run format:check
npm test
npm run build
```

The build checks TypeScript before generating `frontend/dist/`.
Update and commit `frontend/package-lock.json` with dependency changes.

## Project Status

**Current phase: Development Environment Setup**

The [Phase 0 milestone](https://github.com/nachit0xd/unitrack/milestone/1) is closed.
Phase 1 begins with the backend and frontend foundations, tracked in
[MS-01](https://github.com/nachit0xd/unitrack/milestone/2).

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
