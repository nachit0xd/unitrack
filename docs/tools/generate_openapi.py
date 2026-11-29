
"""Generate the UniTrack initial OpenAPI reference contract."""

import json
from pathlib import Path


def ref(name):
    return {"$ref": f"#/components/schemas/{name}"}


def parameter_ref(name):
    return {"$ref": f"#/components/parameters/{name}"}


def object_schema(properties, required=()):
    return {
        "type": "object",
        "properties": properties,
        "required": list(required),
        "additionalProperties": False,
    }


def response_schema(properties):
    return object_schema(properties, properties.keys())


def nullable(schema):
    return {"anyOf": [schema, {"type": "null"}]}


def array(schema):
    return {"type": "array", "items": schema}


def text(max_length, min_length=1):
    return {
        "type": "string",
        "minLength": min_length,
        "maxLength": max_length,
    }


UUID = {"type": "string", "format": "uuid"}
DATE = {"type": "string", "format": "date"}
DATETIME = {"type": "string", "format": "date-time"}
BOOLEAN = {"type": "boolean"}
COUNT = {"type": "integer", "minimum": 0}

DECIMAL = {
    "type": "string",
    "pattern": r"^(0|[1-9][0-9]{0,2})(\.[0-9]{1,2})?$",
    "description": "Decimal input in the supported domain 0–100.",
}

DECIMAL_OUT = {
    "type": "string",
    "pattern": r"^(0|[1-9][0-9]*)\.[0-9]{2}$",
}

COLOR = {
    "type": "string",
    "pattern": "^#[0-9A-Fa-f]{6}$",
}

EMAIL = {
    "type": "string",
    "format": "email",
    "maxLength": 254,
}

PASSWORD = {
    "type": "string",
    "format": "password",
    "minLength": 15,
    "maxLength": 128,
    "writeOnly": True,
}

TIMESTAMPS = {
    "created_at": DATETIME,
    "updated_at": DATETIME,
}

schemas = {}

# ---------------------------------------------------------
# 1. Shared representations
# ---------------------------------------------------------

schemas["Pagination"] = response_schema({
    "limit": {"type": "integer", "minimum": 1, "maximum": 100},
    "offset": COUNT,
    "total": COUNT,
    "has_more": BOOLEAN,
})

schemas["FieldError"] = response_schema({
    "field": {"type": "string"},
    "code": {"type": "string"},
    "message": {"type": "string"},
})

schemas["ProblemDetails"] = response_schema({
    "type": {"type": "string", "format": "uri-reference"},
    "title": {"type": "string"},
    "status": {"type": "integer"},
    "detail": {"type": "string"},
    "code": {"type": "string"},
    "request_id": UUID,
    "errors": array(ref("FieldError")),
    "context": {"type": "object", "additionalProperties": True},
})

# ---------------------------------------------------------
# 2. Authentication and users
# ---------------------------------------------------------

schemas["RegisterRequest"] = object_schema({
    "display_name": text(100),
    "email": EMAIL,
    "password": PASSWORD,
}, ["display_name", "email", "password"])

schemas["LoginRequest"] = object_schema({
    "email": EMAIL,
    "password": {
        "type": "string",
        "minLength": 1,
        "maxLength": 128,
        "writeOnly": True,
    },
}, ["email", "password"])

schemas["User"] = response_schema({
    "id": UUID,
    "display_name": text(100),
    "email": EMAIL,
    **TIMESTAMPS,
})

schemas["UserUpdate"] = object_schema({
    "display_name": text(100),
}, ["display_name"])

schemas["AuthenticationSession"] = response_schema({
    "user": response_schema({
        "id": UUID,
        "display_name": text(100),
    }),
    "session": response_schema({
        "expires_at": DATETIME,
    }),
})

# ---------------------------------------------------------
# 3. Academic periods
# ---------------------------------------------------------

period_fields = {
    "name": text(100),
    "start_date": DATE,
    "end_date": DATE,
}

schemas["AcademicPeriodCreate"] = object_schema(
    period_fields,
    period_fields.keys(),
)

schemas["AcademicPeriodUpdate"] = {
    **object_schema(period_fields),
    "minProperties": 1,
}

schemas["AcademicPeriod"] = response_schema({
    "id": UUID,
    **period_fields,
    "is_active": BOOLEAN,
    **TIMESTAMPS,
})

# ---------------------------------------------------------
# 4. Courses and grading parameters
# ---------------------------------------------------------

course_basic = {
    "name": text(150),
    "code": nullable(text(30)),
    "credits": nullable({
        "type": "integer",
        "minimum": 0,
        "maximum": 2147483647,
    }),
    "color": nullable(COLOR),
}

grading_input = {
    "min_grade": DECIMAL,
    "max_grade": DECIMAL,
    "passing_grade": DECIMAL,
}

schemas["CourseCreate"] = object_schema({
    **course_basic,
    **grading_input,
}, ["name"])

schemas["CourseUpdate"] = {
    **object_schema(course_basic),
    "minProperties": 1,
}

schemas["GradingParametersUpdate"] = {
    **object_schema(grading_input),
    "minProperties": 1,
}

schemas["Course"] = response_schema({
    "id": UUID,
    "academic_period_id": UUID,
    **course_basic,
    "min_grade": DECIMAL_OUT,
    "max_grade": DECIMAL_OUT,
    "passing_grade": DECIMAL_OUT,
    **TIMESTAMPS,
})

# ---------------------------------------------------------
# 5. Assessments
# ---------------------------------------------------------

assessment_fields = {
    "name": text(150),
    "description": nullable(text(2000, 0)),
    "weight": DECIMAL,
    "grade": nullable(DECIMAL),
    "scheduled_date": nullable(DATE),
    "scheduled_at": nullable(DATETIME),
}

schemas["AssessmentCreate"] = object_schema(
    assessment_fields,
    ["name", "weight"],
)

schemas["AssessmentUpdate"] = {
    **object_schema(assessment_fields),
    "minProperties": 1,
}

schemas["Assessment"] = response_schema({
    "id": UUID,
    "course_id": UUID,
    **assessment_fields,
    "weight": DECIMAL_OUT,
    "grade": nullable(DECIMAL_OUT),
    **TIMESTAMPS,
})

# ---------------------------------------------------------
# 6. Performance
# ---------------------------------------------------------

schemas["CoursePerformance"] = response_schema({
    "registered_weight": DECIMAL_OUT,
    "graded_weight": DECIMAL_OUT,
    "ungraded_weight": DECIMAL_OUT,
    "unallocated_weight": DECIMAL_OUT,
    "current_average": nullable(DECIMAL_OUT),
    "final_average": nullable(DECIMAL_OUT),
    "status": {
        "type": "string",
        "enum": [
            "NOT_STARTED",
            "IN_PROGRESS",
            "PASS_GUARANTEED",
            "PASS_UNREACHABLE",
            "PASSED",
            "FAILED",
        ],
    },
})

schemas["CourseDetails"] = response_schema({
    "course": ref("Course"),
    "performance": ref("CoursePerformance"),
})

schemas["RequiredGrade"] = response_schema({
    "passing_grade": DECIMAL_OUT,
    "remaining_weight": DECIMAL_OUT,
    "unallocated_weight": DECIMAL_OUT,
    "required_average": nullable(DECIMAL_OUT),
    "minimum_possible_final_average": DECIMAL_OUT,
    "maximum_possible_final_average": DECIMAL_OUT,
    "feasibility": {
        "type": "string",
        "enum": [
            "POSSIBLE",
            "GUARANTEED",
            "UNREACHABLE",
            "COMPLETED",
        ],
    },
    "is_estimate": BOOLEAN,
})

# ---------------------------------------------------------
# 7. Calendar
# ---------------------------------------------------------

event_fields = {
    "title": text(150),
    "description": nullable(text(2000, 0)),
    "start_date": nullable(DATE),
    "end_date": nullable(DATE),
    "start_at": nullable(DATETIME),
    "end_at": nullable(DATETIME),
}

schemas["CalendarEventCreate"] = object_schema(
    event_fields,
    ["title"],
)

schemas["CalendarEventUpdate"] = {
    **object_schema(event_fields),
    "minProperties": 1,
}

schemas["CalendarEvent"] = response_schema({
    "id": UUID,
    **event_fields,
    **TIMESTAMPS,
})

schemas["CalendarItem"] = response_schema({
    "type": {
        "type": "string",
        "enum": ["assessment", "custom_event"],
    },
    "id": UUID,
    "title": text(150),
    "course_id": nullable(UUID),
    "course_name": nullable(text(150)),
    "color": nullable(COLOR),
    "start_date": nullable(DATE),
    "end_date": nullable(DATE),
    "start_at": nullable(DATETIME),
    "end_at": nullable(DATETIME),
})

schemas["CalendarMonth"] = response_schema({
    "year": {"type": "integer", "minimum": 1, "maximum": 9999},
    "month": {"type": "integer", "minimum": 1, "maximum": 12},
    "timezone": {"type": "string"},
    "items": array(ref("CalendarItem")),
})

schemas["AssessmentOverview"] = response_schema({
    "assessment": ref("Assessment"),
    "course_name": text(150),
    "academic_period_id": UUID,
})

# ---------------------------------------------------------
# 8. Dashboard
# ---------------------------------------------------------

schemas["DashboardCourse"] = response_schema({
    "course_id": UUID,
    "name": text(150),
    "color": nullable(COLOR),
    "performance": ref("CoursePerformance"),
})

schemas["DashboardSummary"] = response_schema({
    "course_count": COUNT,
    "assessment_count": COUNT,
    "graded_assessment_count": COUNT,
    "ungraded_assessment_count": COUNT,
    "upcoming_assessment_count": COUNT,
})

schemas["Dashboard"] = response_schema({
    "active_period": nullable(ref("AcademicPeriod")),
    "summary": ref("DashboardSummary"),
    "courses": array(ref("DashboardCourse")),
    "upcoming_assessments": {
        **array(ref("AssessmentOverview")),
        "maxItems": 10,
    },
    "ungraded_assessments": {
        **array(ref("AssessmentOverview")),
        "maxItems": 10,
    },
})

# ---------------------------------------------------------
# 9. Conditional deletion
# ---------------------------------------------------------

schemas["DeletionPreview"] = response_schema({
    "resource_type": {
        "type": "string",
        "enum": [
            "academic_period",
            "course",
            "assessment",
            "calendar_event",
        ],
    },
    "resource_id": UUID,
    "resource_name": text(150),
    "affected": response_schema({
        "academic_periods": COUNT,
        "courses": COUNT,
        "assessments": COUNT,
        "calendar_events": COUNT,
    }),
    "is_active_period": BOOLEAN,
    "irreversible": {"type": "boolean", "const": True},
})

# ---------------------------------------------------------
# 10. Paginated collections
# ---------------------------------------------------------

for schema_name in [
    "AcademicPeriod",
    "Course",
    "Assessment",
    "CalendarEvent",
    "AssessmentOverview",
]:
    schemas[f"{schema_name}Page"] = response_schema({
        "items": array(ref(schema_name)),
        "pagination": ref("Pagination"),
    })

# ---------------------------------------------------------
# 11. Reusable parameters
# ---------------------------------------------------------

parameters = {}

for name in ["period_id", "course_id", "assessment_id", "event_id"]:
    parameters[name] = {
        "name": name,
        "in": "path",
        "required": True,
        "schema": UUID,
    }

parameters["Limit"] = {
    "name": "limit",
    "in": "query",
    "schema": {
        "type": "integer",
        "minimum": 1,
        "maximum": 100,
        "default": 50,
    },
}

parameters["Offset"] = {
    "name": "offset",
    "in": "query",
    "schema": {
        "type": "integer",
        "minimum": 0,
        "default": 0,
    },
}

parameters["Origin"] = {
    "name": "Origin",
    "in": "header",
    "required": True,
    "schema": {"type": "string"},
    "description": "Must match the configured APP_ORIGIN.",
}

parameters["CSRF"] = {
    "name": "X-CSRF-Protection",
    "in": "header",
    "required": True,
    "schema": {"type": "string", "const": "1"},
}

parameters["IfMatch"] = {
    "name": "If-Match",
    "in": "header",
    "required": True,
    "schema": {"type": "string"},
    "description": "A single strong deletion confirmation ETag.",
}


def query_parameter(name, schema, required=False):
    return {
        "name": name,
        "in": "query",
        "required": required,
        "schema": schema,
    }


PAGE = [parameter_ref("Limit"), parameter_ref("Offset")]

# ---------------------------------------------------------
# 12. Error responses
# ---------------------------------------------------------

error_descriptions = {
    400: "Malformed request",
    401: "Authentication required or invalid credentials",
    403: "Request security policy rejected",
    404: "Resource unavailable",
    409: "Business or concurrent state conflict",
    412: "Deletion confirmation no longer matches",
    415: "Unsupported request media type",
    422: "Request validation failed",
    428: "Deletion confirmation required",
    429: "Rate limit exceeded",
    500: "Unexpected internal error",
    503: "Service unavailable or uncertain operation outcome",
}

error_responses = {}

for status, description in error_descriptions.items():
    error_responses[f"Error{status}"] = {
        "description": description,
        "content": {
            "application/problem+json": {
                "schema": ref("ProblemDetails")
            }
        },
    }

error_responses["Error429"]["headers"] = {
    "Retry-After": {"schema": {"type": "string"}}
}

error_responses["Error401"]["headers"] = {
    "WWW-Authenticate": {
        "schema": {"type": "string"},
        "description": "Session authentication challenge.",
    }
}

# ---------------------------------------------------------
# 13. Operation construction
# ---------------------------------------------------------

paths = {}

security = [
    {"ProductionSessionCookie": []},
    {"DevelopmentSessionCookie": []},
]


def operation(
    identifier,
    method,
    path,
    tag,
    operation_id,
    output=None,
    body=None,
    status=200,
    public=False,
    optional_session=False,
    priority="Must",
    use_cases=(),
    extra_parameters=(),
    errors=(),
    description="",
    preview=False,
    deletion=False,
    cookie=False,
):
    method = method.lower()
    
    params = []

    # Automatically resolve path parameters.
    for name in [
        "period_id",
        "course_id",
        "assessment_id",
        "event_id",
    ]:
        if "{" + name + "}" in path:
            params.append(parameter_ref(name))

    # State-changing requests require CSRF protection.
    if method in {"post", "put", "patch", "delete"}:
        params.extend([
            parameter_ref("Origin"),
            parameter_ref("CSRF"),
        ])

    if deletion:
        params.append(parameter_ref("IfMatch"))

    params.extend(extra_parameters)

    success_descriptions = {
        200: "Operation completed successfully",
        201: "Resource created successfully",
        204: "Operation completed without response content",
    }

    success_response = {
        "description": success_descriptions[status],
        "headers": {
            "Cache-Control": {
                "schema": {
                    "type": "string",
                    "const": "no-store",
                }
            },
            "X-Request-ID": {
                "schema": UUID
            },
        },
    }

    if output is not None and status != 204:
        success_response["content"] = {
            "application/json": {
                "schema": ref(output)
            }
        }

    if status == 201 and identifier != "API-001":
        success_response["headers"]["Location"] = {
            "schema": {
                "type": "string",
                "format": "uri-reference",
            },
            "description": "URI of the created resource.",
        }

    if preview:
        success_response["headers"]["ETag"] = {
            "schema": {"type": "string"},
            "description": "Strong deletion confirmation fingerprint.",
        }

    if cookie:
        success_response["headers"]["Set-Cookie"] = {
            "schema": {"type": "string"},
            "description": (
                "Establishes or expires the authentication cookie."
            ),
        }

    response_codes = {400, 422, 500, 503}
    response_codes.update(errors)

    if not public and not optional_session:
        response_codes.add(401)

    if method in {"post", "put", "patch", "delete"}:
        response_codes.add(403)

    if body is not None:
        response_codes.add(415)

    if deletion:
        response_codes.update({412, 428})

    responses = {
        str(status): success_response,
    }

    for error_status in sorted(response_codes):
        responses[str(error_status)] = {
            "$ref": (
                f"#/components/responses/Error{error_status}"
            )
        }

    definition = {
        "tags": [tag],
        "summary": operation_id.replace("_", " ").capitalize(),
        "operationId": operation_id,
        "description": description,
        "x-unitrack-id": identifier,
        "x-priority": priority,
        "x-use-cases": list(use_cases),
        "responses": responses,
    }

    if public:
        definition["security"] = []

    elif optional_session:
        definition["security"] = [{}, *security]

    else:
        definition["security"] = security

    if params:
        definition["parameters"] = params

    if body is not None:
        definition["requestBody"] = {
            "required": True,
            "content": {
                "application/json": {
                    "schema": ref(body)
                }
            },
        }

    paths.setdefault(path, {})[method] = definition


# ---------------------------------------------------------
# 14. Authentication and user endpoints
# ---------------------------------------------------------

operation(
    "API-001",
    "POST",
    "/auth/register",
    "Authentication",
    "register_account",
    output="User",
    body="RegisterRequest",
    status=201,
    public=True,
    use_cases=["UC-001"],
    errors=[409, 429],
    description=(
        "Register a new account. Successful registration "
        "does not establish an authentication session."
    ),
)

operation(
    "API-002",
    "POST",
    "/auth/login",
    "Authentication",
    "log_in",
    output="AuthenticationSession",
    body="LoginRequest",
    public=True,
    use_cases=["UC-002"],
    errors=[401, 429],
    cookie=True,
    description=(
        "Authenticate credentials and establish a new "
        "opaque server-side session."
    ),
)

operation(
    "API-003",
    "POST",
    "/auth/logout",
    "Authentication",
    "log_out",
    status=204,
    optional_session=True,
    use_cases=["UC-003"],
    cookie=True,
    description=(
        "Revoke the current session and expire its cookie. "
        "An absent or already invalid session may also "
        "produce a successful empty response."
    ),
)

operation(
    "API-004",
    "GET",
    "/auth/session",
    "Authentication",
    "get_authentication_session",
    output="AuthenticationSession",
    description=(
        "Retrieve the authenticated identity and absolute "
        "session expiration."
    ),
)

operation(
    "API-005",
    "GET",
    "/users/me",
    "Users",
    "get_current_user",
    output="User",
    priority="Should",
    use_cases=["UC-004"],
)

operation(
    "API-006",
    "PATCH",
    "/users/me",
    "Users",
    "update_current_user",
    output="User",
    body="UserUpdate",
    priority="Should",
    use_cases=["UC-005"],
)


# ---------------------------------------------------------
# 15. Academic period endpoints
# ---------------------------------------------------------

operation(
    "API-007",
    "POST",
    "/academic-periods",
    "Academic Periods",
    "create_academic_period",
    output="AcademicPeriod",
    body="AcademicPeriodCreate",
    status=201,
    use_cases=["UC-006"],
    description="Create an initially inactive academic period.",
)

operation(
    "API-008",
    "GET",
    "/academic-periods",
    "Academic Periods",
    "list_academic_periods",
    output="AcademicPeriodPage",
    use_cases=["UC-007", "UC-011"],
    extra_parameters=[
        *PAGE,
        query_parameter("is_active", BOOLEAN),
    ],
    description="List periods ordered by start_date DESC, id ASC.",
)

operation(
    "API-009",
    "GET",
    "/academic-periods/{period_id}",
    "Academic Periods",
    "get_academic_period",
    output="AcademicPeriod",
    use_cases=["UC-008", "UC-011"],
    errors=[404],
)

operation(
    "API-010",
    "PATCH",
    "/academic-periods/{period_id}",
    "Academic Periods",
    "update_academic_period",
    output="AcademicPeriod",
    body="AcademicPeriodUpdate",
    use_cases=["UC-008"],
    errors=[404, 409],
)

operation(
    "API-011",
    "DELETE",
    "/academic-periods/{period_id}",
    "Academic Periods",
    "delete_academic_period",
    status=204,
    use_cases=["UC-009"],
    errors=[404, 409],
    deletion=True,
    description=(
        "Permanently delete the period and its dependent "
        "courses and assessments after confirmation."
    ),
)

operation(
    "API-012",
    "POST",
    "/academic-periods/{period_id}/activate",
    "Academic Periods",
    "activate_academic_period",
    output="AcademicPeriod",
    use_cases=["UC-010"],
    errors=[404, 409],
    description=(
        "Atomically deactivate the previous active period "
        "and activate the selected period."
    ),
)


# ---------------------------------------------------------
# 16. Course endpoints
# ---------------------------------------------------------

operation(
    "API-013",
    "POST",
    "/academic-periods/{period_id}/courses",
    "Courses",
    "create_course",
    output="Course",
    body="CourseCreate",
    status=201,
    use_cases=["UC-012"],
    errors=[404, 409],
)

operation(
    "API-014",
    "GET",
    "/academic-periods/{period_id}/courses",
    "Courses",
    "list_courses",
    output="CoursePage",
    use_cases=["UC-013"],
    extra_parameters=PAGE,
    errors=[404],
    description="List courses ordered by name ASC, id ASC.",
)

operation(
    "API-015",
    "GET",
    "/courses/{course_id}",
    "Courses",
    "get_course_details",
    output="CourseDetails",
    use_cases=["UC-014", "UC-025"],
    errors=[404],
)

operation(
    "API-016",
    "PATCH",
    "/courses/{course_id}",
    "Courses",
    "update_course",
    output="Course",
    body="CourseUpdate",
    use_cases=["UC-015", "UC-018"],
    errors=[404, 409],
)

operation(
    "API-017",
    "DELETE",
    "/courses/{course_id}",
    "Courses",
    "delete_course",
    status=204,
    use_cases=["UC-016"],
    errors=[404, 409],
    deletion=True,
)

operation(
    "API-018",
    "PATCH",
    "/courses/{course_id}/grading-parameters",
    "Courses",
    "update_grading_parameters",
    output="Course",
    body="GradingParametersUpdate",
    priority="Should",
    use_cases=["UC-017"],
    errors=[404, 409],
    description=(
        "Update grading parameters without invalidating "
        "existing assessment grades."
    ),
)


# ---------------------------------------------------------
# 17. Assessment endpoints
# ---------------------------------------------------------

operation(
    "API-019",
    "POST",
    "/courses/{course_id}/assessments",
    "Assessments",
    "create_assessment",
    output="Assessment",
    body="AssessmentCreate",
    status=201,
    use_cases=["UC-019"],
    errors=[404, 409],
)

operation(
    "API-020",
    "GET",
    "/courses/{course_id}/assessments",
    "Assessments",
    "list_assessments",
    output="AssessmentPage",
    use_cases=["UC-020"],
    extra_parameters=[
        *PAGE,
        query_parameter(
            "grading_status",
            {
                "type": "string",
                "enum": ["graded", "ungraded"],
            },
        ),
        query_parameter(
            "schedule_status",
            {
                "type": "string",
                "enum": ["scheduled", "unscheduled"],
            },
        ),
    ],
    errors=[404],
    description="Order assessments by created_at ASC, id ASC.",
)

operation(
    "API-021",
    "GET",
    "/assessments/{assessment_id}",
    "Assessments",
    "get_assessment",
    output="Assessment",
    use_cases=["UC-020"],
    errors=[404],
)

operation(
    "API-022",
    "PATCH",
    "/assessments/{assessment_id}",
    "Assessments",
    "update_assessment",
    output="Assessment",
    body="AssessmentUpdate",
    use_cases=["UC-021", "UC-023", "UC-024"],
    errors=[404, 409],
    description=(
        "Partially update assessment information, grades, "
        "weights, or scheduling. Validate the resulting state."
    ),
)

operation(
    "API-023",
    "DELETE",
    "/assessments/{assessment_id}",
    "Assessments",
    "delete_assessment",
    status=204,
    use_cases=["UC-022"],
    errors=[404, 409],
    deletion=True,
)


# ---------------------------------------------------------
# 18. Academic performance endpoints
# ---------------------------------------------------------

operation(
    "API-024",
    "GET",
    "/courses/{course_id}/performance",
    "Performance",
    "get_course_performance",
    output="CoursePerformance",
    use_cases=["UC-014", "UC-025"],
    errors=[404],
)

operation(
    "API-025",
    "GET",
    "/courses/{course_id}/required-grade",
    "Performance",
    "get_required_grade",
    output="RequiredGrade",
    use_cases=["UC-026"],
    errors=[404],
    description=(
        "Calculate the required average over the entire "
        "remaining course weight and determine passing "
        "feasibility."
    ),
)


# ---------------------------------------------------------
# 19. Academic calendar endpoints
# ---------------------------------------------------------

operation(
    "API-026",
    "GET",
    "/calendar",
    "Calendar",
    "get_academic_calendar",
    output="CalendarMonth",
    use_cases=["UC-027"],
    extra_parameters=[
        query_parameter(
            "year",
            {
                "type": "integer",
                "minimum": 1,
                "maximum": 9998,
            },
            required=True,
        ),
        query_parameter(
            "month",
            {
                "type": "integer",
                "minimum": 1,
                "maximum": 12,
            },
            required=True,
        ),
    ],
    description=(
        "Retrieve authorized scheduled assessments and "
        "supported custom events intersecting the "
        "requested calendar month."
    ),
)

operation(
    "API-027",
    "GET",
    "/calendar/upcoming-assessments",
    "Calendar",
    "list_upcoming_assessments",
    output="AssessmentOverviewPage",
    use_cases=["UC-028"],
    extra_parameters=PAGE,
    description=(
        "List future scheduled assessments, ordered by "
        "local calendar date, date-only modality, "
        "scheduled instant, and identifier."
    ),
)


# ---------------------------------------------------------
# 20. Custom calendar event endpoints
# ---------------------------------------------------------

operation(
    "API-028",
    "POST",
    "/calendar-events",
    "Calendar Events",
    "create_calendar_event",
    output="CalendarEvent",
    body="CalendarEventCreate",
    status=201,
    priority="Should",
    use_cases=["UC-029"],
)

operation(
    "API-029",
    "GET",
    "/calendar-events",
    "Calendar Events",
    "list_calendar_events",
    output="CalendarEventPage",
    priority="Should",
    use_cases=["UC-030"],
    extra_parameters=PAGE,
    description="Order events by created_at DESC, id ASC.",
)

operation(
    "API-030",
    "GET",
    "/calendar-events/{event_id}",
    "Calendar Events",
    "get_calendar_event",
    output="CalendarEvent",
    priority="Should",
    use_cases=["UC-030"],
    errors=[404],
)

operation(
    "API-031",
    "PATCH",
    "/calendar-events/{event_id}",
    "Calendar Events",
    "update_calendar_event",
    output="CalendarEvent",
    body="CalendarEventUpdate",
    priority="Should",
    use_cases=["UC-031"],
    errors=[404, 409],
)

operation(
    "API-032",
    "DELETE",
    "/calendar-events/{event_id}",
    "Calendar Events",
    "delete_calendar_event",
    status=204,
    priority="Should",
    use_cases=["UC-032"],
    errors=[404, 409],
    deletion=True,
)


# ---------------------------------------------------------
# 21. Academic dashboard endpoint
# ---------------------------------------------------------

operation(
    "API-033",
    "GET",
    "/dashboard",
    "Dashboard",
    "get_academic_dashboard",
    output="Dashboard",
    use_cases=["UC-033", "UC-034"],
    description=(
        "Return a consistent academic overview of the "
        "active period. An absent active period is a "
        "valid empty dashboard state."
    ),
)


# ---------------------------------------------------------
# 22. Deletion preview endpoints
# ---------------------------------------------------------

preview_operations = [
    (
        "API-034",
        "/academic-periods/{period_id}/deletion-preview",
        "Academic Periods",
        "preview_academic_period_deletion",
        "UC-009",
        "Must",
    ),
    (
        "API-035",
        "/courses/{course_id}/deletion-preview",
        "Courses",
        "preview_course_deletion",
        "UC-016",
        "Must",
    ),
    (
        "API-036",
        "/assessments/{assessment_id}/deletion-preview",
        "Assessments",
        "preview_assessment_deletion",
        "UC-022",
        "Must",
    ),
    (
        "API-037",
        "/calendar-events/{event_id}/deletion-preview",
        "Calendar Events",
        "preview_calendar_event_deletion",
        "UC-032",
        "Should",
    ),
]

for (
    identifier,
    path,
    tag,
    operation_id,
    use_case,
    priority,
) in preview_operations:

    operation(
        identifier,
        "GET",
        path,
        tag,
        operation_id,
        output="DeletionPreview",
        priority=priority,
        use_cases=[use_case],
        errors=[404],
        preview=True,
        description=(
            "Retrieve the affected resource summary and "
            "the strong fingerprint required for "
            "conditional deletion."
        ),
    )


# ---------------------------------------------------------
# 23. Schema refinements
# ---------------------------------------------------------

# Restrict academic decimal values to the global
# supported domain from 0.00 to 100.00.

DECIMAL["pattern"] = (
    r"^(100(\.0{1,2})?|"
    r"(0|[1-9][0-9]?)(\.[0-9]{1,2})?)$"
)

DECIMAL_OUT["pattern"] = (
    r"^(100\.00|(0|[1-9][0-9]?)\.[0-9]{2})$"
)

schemas["AssessmentCreate"]["description"] = (
    "Weight must be greater than zero. Total course "
    "weight must not exceed 100%. Grades must respect "
    "the associated course scale."
)

schemas["AssessmentCreate"]["not"] = {
    "required": ["scheduled_date", "scheduled_at"],
    "properties": {
        "scheduled_date": DATE,
        "scheduled_at": DATETIME,
    },
}

schemas["AssessmentUpdate"]["description"] = (
    "Omitted fields remain unchanged. Explicit null "
    "clears nullable fields. Scheduling modalities "
    "must be exclusive in the resulting resource."
)

schemas["AssessmentUpdate"]["not"] = {
    "required": ["scheduled_date", "scheduled_at"],
    "properties": {
        "scheduled_date": DATE,
        "scheduled_at": DATETIME,
    },
}

schemas["CalendarEventCreate"]["oneOf"] = [
    {
        "required": ["start_date"],
        "properties": {
            "start_date": DATE,
            "start_at": {"type": "null"},
            "end_at": {"type": "null"},
        },
    },
    {
        "required": ["start_at"],
        "properties": {
            "start_at": DATETIME,
            "start_date": {"type": "null"},
            "end_date": {"type": "null"},
        },
    },
]

schemas["CalendarEventUpdate"]["description"] = (
    "Validate the complete resulting event. Exactly "
    "one start modality is required. The end modality "
    "must match the start modality."
)

schemas["CourseCreate"]["description"] = (
    "Default grading parameters are 1.00, 7.00 and 4.00. "
    "Custom grading parameters have Should priority. "
    "Credits and colors have Could priority."
)

schemas["CourseUpdate"]["description"] = (
    "Update descriptive attributes only. Credits and "
    "colors have Could priority."
)

schemas["CalendarMonth"]["properties"]["year"]["maximum"] = 9998

for schema_name in ["CourseCreate", "CourseUpdate"]:
    for field_name in ["credits", "color"]:
        schemas[schema_name]["properties"][field_name][
            "x-priority"
        ] = "Could"

additional_traceability = {
    "API-004": ["UC-002"],
    "API-013": ["UC-018"],
}

for path_operations in paths.values():
    for definition in path_operations.values():
        identifier = definition["x-unitrack-id"]

        additional_cases = additional_traceability.get(
            identifier,
            [],
        )

        definition["x-use-cases"] = sorted(
            set(definition["x-use-cases"])
            | set(additional_cases)
        )

course_defaults = {
    "min_grade": "1.00",
    "max_grade": "7.00",
    "passing_grade": "4.00",
}

for field, default in course_defaults.items():
    field_schema = schemas["CourseCreate"]["properties"][field]

    schemas["CourseCreate"]["properties"][field] = {
        **field_schema,
        "default": default,
        "x-priority": "Should",
    }

WEIGHT_INPUT = {
    "type": "string",
    "pattern": (
        r"^(100(\.0{1,2})?"
        r"|[1-9][0-9]?(\.[0-9]{1,2})?"
        r"|0\.(0[1-9]|[1-9][0-9]?))$"
    ),
    "description": (
        "Positive assessment weight up to 100.00, "
        "with at most two decimal positions."
    ),
}

schemas["AssessmentCreate"]["properties"]["weight"] = (
    WEIGHT_INPUT
)

schemas["AssessmentUpdate"]["properties"]["weight"] = (
    WEIGHT_INPUT
)

# ---------------------------------------------------------
# 24. OpenAPI document
# ---------------------------------------------------------

tag_names = [
    "Authentication",
    "Users",
    "Academic Periods",
    "Courses",
    "Assessments",
    "Performance",
    "Calendar",
    "Calendar Events",
    "Dashboard",
]

document = {
    "openapi": "3.1.0",
    "info": {
        "title": "UniTrack REST API",
        "version": "1.0.0",
        "description": (
            "Initial design contract for UniTrack. "
            "Includes mandatory and planned optional "
            "MVP functionality. Implementation and "
            "runtime verification remain pending."
        ),
    },
    "servers": [
        {"url": "/api/v1"}
    ],
    "tags": [
        {"name": name}
        for name in tag_names
    ],
    "paths": paths,
    "components": {
        "securitySchemes": {
            "ProductionSessionCookie": {
                "type": "apiKey",
                "in": "cookie",
                "name": "__Host-unitrack_session",
                "description": (
                    "Production opaque HttpOnly session cookie."
                ),
            },
            "DevelopmentSessionCookie": {
                "type": "apiKey",
                "in": "cookie",
                "name": "unitrack_session",
                "description": (
                    "Local HTTP development session cookie."
                ),
            },
        },
        "parameters": parameters,
        "schemas": schemas,
        "responses": error_responses,
    },
}


# ---------------------------------------------------------
# 25. Structural verification
# ---------------------------------------------------------

operations = [
    definition
    for path_operations in paths.values()
    for definition in path_operations.values()
]

identifiers = [
    definition["x-unitrack-id"]
    for definition in operations
]

operation_ids = [
    definition["operationId"]
    for definition in operations
]

expected_identifiers = {
    f"API-{number:03d}"
    for number in range(1, 38)
}

assert len(operations) == 37
assert len(set(identifiers)) == 37
assert set(identifiers) == expected_identifiers
assert len(set(operation_ids)) == 37

covered_use_cases = {
    use_case
    for definition in operations
    for use_case in definition["x-use-cases"]
}

expected_use_cases = {
    f"UC-{number:03d}"
    for number in range(1, 35)
}

assert covered_use_cases == expected_use_cases

mandatory_count = sum(
    definition["x-priority"] == "Must"
    for definition in operations
)

optional_count = sum(
    definition["x-priority"] == "Should"
    for definition in operations
)

assert mandatory_count == 28
assert optional_count == 9


# ---------------------------------------------------------
# 26. Export reference specification
# ---------------------------------------------------------

def main():
    output_path = (
        Path(__file__).resolve().parents[1]
        / "design"
        / "openapi.yaml"
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_path.write_text(
        json.dumps(
            document,
            indent=2,
            ensure_ascii=False,
        ) + "\n",
        encoding="utf-8",
    )

    print("UniTrack OpenAPI specification generated.")
    print(f"Output: {output_path}")
    print(f"Paths: {len(paths)}")
    print(f"Operations: {len(operations)}")
    print(f"Mandatory operations: {mandatory_count}")
    print(f"Should operations: {optional_count}")
    print(f"Reusable schemas: {len(schemas)}")
    print(f"Covered use cases: {len(covered_use_cases)}")


if __name__ == "__main__":
    main()
