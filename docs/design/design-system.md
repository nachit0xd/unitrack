
# UniTrack — Design System

## Document Information

| Field | Value |
|---|---|
| Project | UniTrack |
| Document | Design System Specification |
| Version | 1.1 |
| Status | Design Foundations and Figma Reference Library |
| Project Phase | Phase 0 - Planning and Design |
| Initial Theme | Light |

## 1. Introduction

### 1.1. Purpose

The UniTrack design system establishes
reusable visual and interaction conventions
for the application frontend.

Its purpose is to support consistency,
maintainability, accessibility, and efficient
component implementation.

### 1.2. Scope

The design system includes:

- Visual identity.
- Color foundations.
- Typography.
- Spacing and dimensions.
- Component responsibilities.
- Iconography.
- Responsive layout foundations.
- Accessibility principles.
- Design token definitions.

The design system does not represent
an implemented React component library.

## 2. Visual Identity

UniTrack shall use a functional and
minimalist productivity-oriented interface.

The initial visual identity combines:

- Blue primary interactions.
- Dark slate navigation.
- Light content surfaces.
- Neutral supporting colors.
- Clear typographic hierarchy.
- Line-based iconography.
- Moderate component corner radii.

Unnecessary visual decoration shall
not interfere with academic information.

The initial application shall use
a light theme.

Dark theme support remains outside
the mandatory MVP.

A definitive logo and comprehensive
commercial branding package are not
required by the current project scope.

## 3. Color System

### 3.1. Brand Colors

| Token | Value |
|---|---|
| color-primary | #2563EB |
| color-primary-hover | #1D4ED8 |
| color-primary-active | #1E40AF |
| color-primary-subtle | #EFF6FF |
| color-on-primary | #FFFFFF |

Primary colors shall identify principal
interactive actions and relevant
selected navigation elements.

### 3.2. Surface Colors

| Token | Value |
|---|---|
| color-background | #F8FAFC |
| color-surface | #FFFFFF |
| color-surface-muted | #F1F5F9 |
| color-navigation | #0F172A |
| color-navigation-hover | #1E293B |

The main application background and
content surfaces shall remain visually
distinct without excessive elevation.

### 3.3. Text Colors

| Token | Value |
|---|---|
| color-text | #0F172A |
| color-text-secondary | #475569 |
| color-text-muted | #64748B |
| color-text-inverse | #FFFFFF |
| color-navigation-text | #CBD5E1 |
| color-navigation-text-muted | #94A3B8 |

Text colors shall be selected according
to their actual adjacent background.

### 3.4. Border and Focus Colors

| Token | Value |
|---|---|
| color-border | #E2E8F0 |
| color-border-control | #64748B |
| color-border-strong | #94A3B8 |
| color-focus | #2563EB |
| color-focus-inverse | #93C5FD |

Decorative borders shall be distinguished
from borders required to identify controls.

Interactive controls and focus indicators
shall provide appropriate contrast.

### 3.5. Semantic Colors

| Semantic Role | Foreground | Subtle Background |
|---|---|---|
| Success | #15803D | #F0FDF4 |
| Warning | #92400E | #FFFBEB |
| Danger | #B91C1C | #FEF2F2 |
| Information | #1D4ED8 | #EFF6FF |

Semantic colors shall communicate
meaningful application conditions.

Color shall not be the only method
of communicating status.

### 3.6. Academic Status Colors

| Academic Status | Presentation Role |
|---|---|
| NOT_STARTED | Neutral |
| IN_PROGRESS | Information |
| PASS_GUARANTEED | Success |
| PASS_UNREACHABLE | Warning |
| PASSED | Success |
| FAILED | Danger |

Status identifiers shall remain
consistent with the approved
Business Rules and REST API contracts.

Text labels shall be available for
every academic status.

### 3.7. Course Colors

Optional course colors shall serve
as supplementary resource identifiers.

User-selected colors shall not replace
accessible text colors or semantic
academic status representations.

When no course color is available,
the interface shall use a suitable
default visual treatment.

## 4. Typography

### 4.1. Font Family

The preferred application typeface is Inter.

The fallback stack includes system-ui,
Segoe UI, and generic sans-serif fonts.

The implementation shall remain usable
when the preferred typeface is unavailable.

### 4.2. Type Scale

| Role | Size | Weight | Line Height |
|---|---|---|---|
| Display | 32px | 700 | 1.25 |
| Heading 1 | 28px | 700 | 1.30 |
| Heading 2 | 22px | 600 | 1.35 |
| Heading 3 | 18px | 600 | 1.40 |
| Body | 16px | 400 | 1.50 |
| Small | 14px | 400-500 | 1.50 |
| Caption | 12px | 400 | 1.50 |

Relative units should be used for
font size definitions.

Visual heading appearance shall not
replace semantic HTML heading structure.

### 4.3. Numeric Typography

Academic values should use tabular
numeric glyphs where alignment
improves readability.

Grades and percentages shall follow
the approved presentation conventions.

## 5. Spacing and Geometry

### 5.1. Spacing Scale

The base spacing unit is 4px.

The initial spacing values are:

    4, 8, 12, 16, 24, 32, 40, 48, 64px

Components shall use the shared scale
rather than arbitrary recurring values.

### 5.2. Corner Radius

| Role | Radius |
|---|---|
| Small indicator | 6px |
| Standard control | 8px |
| Card | 12px |
| Dialog | 16px |
| Circular element | Full |

### 5.3. Elevation

Ordinary content cards shall use
subtle borders or limited elevation.

Floating menus, overlays, and dialogs
may use stronger elevation.

Shadows shall remain secondary to
content structure and visual hierarchy.

## 6. Layout Foundations

### 6.1. Dimensions

| Element | Initial Dimension |
|---|---|
| Desktop sidebar | 248px |
| Compact sidebar | 72px |
| Topbar | 64px |
| Maximum content width | 1440px |
| Desktop page padding | 32px |
| Tablet page padding | 24px |
| Mobile page padding | 16px |
| Standard control minimum height | 44px |
| Authentication form maximum width | 440px |
| Small dialog maximum width | 420px |
| Standard dialog maximum width | 560px |
| Large dialog maximum width | 720px |

These values represent responsive design
foundations rather than fixed screen
requirements.

### 6.2. Viewport Categories

| Category | Width |
|---|---|
| Mobile | Below 768px |
| Tablet | 768px to 1023px |
| Desktop | 1024px and above |

Responsive behavior shall preserve
content readability and access
to essential operations.

### 6.3. Layout Principles

Main application content shall adapt
to available viewport space.

Cards and collections shall support
responsive column arrangements.

Fixed component dimensions shall not
cause unnecessary horizontal overflow.

Dense tables may use an accessible
alternative representation or controlled
horizontal scrolling when appropriate.

## 7. Component Catalog

### 7.1. Basic Controls and Forms

| ID | Component | Responsibility |
|---|---|---|
| CMP-001 | Button | User actions and action variants. |
| CMP-002 | IconButton | Compact accessible actions. |
| CMP-003 | TextInput | Text input. |
| CMP-004 | PasswordInput | Password input. |
| CMP-005 | DecimalInput | Academic decimal input. |
| CMP-006 | Select | Option selection. |
| CMP-007 | DateInput | Calendar date input. |
| CMP-008 | DateTimeInput | Date and time input. |
| CMP-009 | TextArea | Extended text input. |
| CMP-010 | FormField | Associated labels, help, and errors. |

### 7.2. Presentation and Feedback

| ID | Component | Responsibility |
|---|---|---|
| CMP-011 | Card | Group related content. |
| CMP-012 | StatusIndicator | Communicate meaningful states. |
| CMP-013 | ProgressBar | Present weighted progress. |
| CMP-014 | DataTable | Present tabular information. |
| CMP-015 | Pagination | Navigate paginated collections. |
| CMP-016 | Modal | Accessible dialog presentation. |
| CMP-017 | ConfirmationDialog | Confirm destructive operations. |
| CMP-018 | Alert | Persistent contextual feedback. |
| CMP-019 | Toast | Temporary supplementary feedback. |
| CMP-020 | LoadingState | Represent ongoing retrieval. |
| CMP-021 | EmptyState | Represent valid data absence. |
| CMP-022 | ErrorState | Represent retrieval or application failures. |

### 7.3. Navigation Components

| ID | Component | Responsibility |
|---|---|---|
| CMP-023 | Sidebar | Primary application navigation. |
| CMP-024 | Topbar | Shared application header. |
| CMP-025 | Breadcrumbs | Hierarchical navigation. |
| CMP-026 | PeriodSelector | Active academic context selection. |
| CMP-033 | PageHeader | Page identity and contextual actions. |

### 7.4. Academic Components

| ID | Component | Responsibility |
|---|---|---|
| CMP-027 | MetricCard | Display academic indicators. |
| CMP-028 | CourseCard | Display course information. |
| CMP-029 | PerformanceSummary | Present academic performance and feasibility. |
| CMP-030 | AssessmentList | Present assessment management information. |
| CMP-031 | CalendarGrid | Display month-based calendar information. |
| CMP-032 | AgendaList | Display chronological scheduled items. |
| CMP-034 | PeriodCard | Display academic period information. |

Component identifiers describe planned
responsibilities.

They do not require a fixed file count
or prohibit implementation refinements.

## 8. Component Interaction Conventions

### 8.1. Button Variants

The initial button variants are:

- Primary.
- Secondary.
- Text or ghost.
- Destructive.

A single primary action should be
preferred within a small action group.

Destructive actions shall remain
distinguishable from ordinary submission
or navigation actions.

### 8.2. Interactive States

Supported interaction states include:

- Default.
- Hover.
- Focus visible.
- Active.
- Disabled.
- Loading.
- Invalid.

Not every state applies to every
component category.

Keyboard focus shall remain visible.

### 8.3. Form Conventions

Form controls shall have meaningful labels.

Placeholder text shall not replace
required field labels.

Field errors shall be associated with
their corresponding input controls.

Submission failures shall preserve
user-entered information where appropriate.

Repeated submission shall be prevented
while a mutation is pending.

### 8.4. Feedback Conventions

Successful operations may provide
temporary supplementary feedback.

Errors requiring user action shall
remain available within the relevant
page or form context.

Essential information shall not
depend exclusively on temporary toasts.

## 9. Academic Visualization

### 9.1. Academic Metrics

Academic metrics shall identify:

- The meaning of the displayed value.
- Its relevant academic context.
- Its partial, final, or estimated nature
  when applicable.

### 9.2. Weight Distribution

Academic weight visualization shall
distinguish:

- Graded weight.
- Registered ungraded weight.
- Unallocated weight.

The corresponding percentage values
shall also be available as text.

### 9.3. Required Grade Presentation

Required grade information shall use
the authoritative backend result.

The presentation shall account for:

- Passing grade.
- Remaining weight.
- Required average.
- Passing feasibility.
- Estimation status.

Unavailable required averages shall
not be displayed as zero.

### 9.4. Course Card Variants

The base course card shall support
the Course resource representation.

An enriched variant may display
performance data when the corresponding
API response provides it.

The interface shall not introduce
unnecessary per-course requests solely
to populate optional card indicators.

### 9.5. Historical Visualization

Advanced historical trend charts
are outside the initial design scope.

The interface shall not present a
historical grade timeline that is
unsupported by the persistence model.

## 10. Iconography

The approved implementation icon library is Lucide React. The Figma file includes 25 local vector components imported from official Lucide SVG assets, named Icon/Lucide/icon-name. Base size is 24 × 24px with original line geometry; navigation uses 20px, buttons 16px, alerts 18px and academic cards 20px. Use semantic color variables for contextual stroke/fill colors. Text remains present for status and action meaning. The initial subset uses trash for deletion and info for warnings where a dedicated warning SVG was unavailable.

Inventory: book-open, layout-dashboard, calendar-days, user-round, layers, log-out, menu, plus, pencil, info, circle-x, circle-check, save, log-in, user-plus, trash, arrow-left, percent, chart-column, clock, clipboard-list, badge-check, chevron-right, x, shield-check.

Source: [Lucide repository](https://github.com/lucide-icons/lucide); retain applicable [license notices](https://github.com/lucide-icons/lucide/blob/main/LICENSE) when distributing icon artwork.

Iconography shall use a consistent
line-based visual style.

Icons shall support navigation,
actions, statuses, and contextual
information.

Icon-only interactive controls shall
provide accessible names.

Decorative icons shall not introduce
unnecessary accessible content.

## 11. Motion and Layering

Motion shall support interaction
feedback rather than decoration.

The initial transition durations are:

- Fast: 120ms.
- Normal: 180ms.
- Slow: 240ms.

Nonessential motion shall respect
prefers-reduced-motion.

Overlay, dialog, navigation, and
feedback layers shall use consistent
stacking conventions.

## 12. Accessibility Foundations

The initial accessibility target is
WCAG 2.2 Level AA.

The design shall consider:

- Text contrast requirements.
- Non-text contrast requirements.
- Visible keyboard focus.
- Keyboard operability.
- Meaningful accessible names.
- Explicit form labels.
- Error identification.
- Semantic document structure.
- Reduced-motion preferences.
- Responsive text and content reflow.

Standard interactive controls should
provide comfortable target dimensions,
preferably at least 44 by 44 CSS pixels.

Academic information shall not rely
on color alone.

The design system does not independently
establish WCAG conformance.

Accessibility shall be verified
during component and interface testing.

## 13. Design Tokens

The reference CSS design tokens are
maintained in:

[Design Tokens Reference](design-tokens.css)

The tokens define:

- Brand colors.
- Surface and text colors.
- Semantic colors.
- Academic visualization colors.
- Typography.
- Spacing.
- Border radii.
- Elevation.
- Layout dimensions.
- Layer ordering.
- Motion durations.

The frontend implementation shall
use CSS custom properties and CSS
Modules according to the approved
Software Architecture specification.

## 14. Design Artifact Organization

The initial visual design artifacts
may be maintained in Figma or an
equivalent design tool.

The proposed organization includes:

- Cover.
- Foundations.
- Components.
- Desktop Wireframes.
- Mobile Wireframes.
- User Flows.
- Optional interactive prototype.

Exported visual documentation shall
be maintained in the repository
when required.

The technical design documents shall
remain usable without requiring
access to a proprietary design tool.

### 14.1. Materialized reference library

[Editable Figma file](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design) · [Wireframe inventory](../wireframes/README.md)

The existing file contains 91 variables in Primitives (22), Colors (35), Spacing (9), Geometry (14) and Typography (11), plus seven text styles. The initial 27 main components/variants comprise Button (6), Field (4), AcademicStatus (6), Alert (4), NavItem (2), MetricCard, CourseCard, PeriodCard, WeightDistribution and AssessmentRow. The 25 additional Lucide components bring the total to 52. Shared components use nested icon instances; screen navigation and button instances were adjusted for their labels.

The CSS tokens remain the implementation reference. Not every CSS token (e.g. motion, shadows and layer ordering) has a corresponding Figma variable. The 34 CMP responsibilities describe planned React behavior, not 34 Figma component families. The full interactive prototype is optional and remains unbuilt.

## 15. Design Decisions

| ID | Decision |
|---|---|
| DS-001 | Functional minimalist visual direction. |
| DS-002 | Light theme with dark navigation. |
| DS-003 | Blue primary color system. |
| DS-004 | Semantic colors with accompanying text. |
| DS-005 | Inter typography with system fallbacks. |
| DS-006 | Four-pixel spacing foundation. |
| DS-007 | Shared responsive layout dimensions. |
| DS-008 | Reusable component responsibility catalog. |
| DS-009 | Line-based Lucide iconography. |
| DS-010 | CSS custom property design tokens. |
| DS-011 | WCAG 2.2 AA accessibility target. |
| DS-012 | Limited and preference-aware motion. |
| DS-013 | Backend-authoritative academic visualizations. |

Decisions may be revised based on
implementation evidence and usability
verification.

## 16. Related Documentation

- [User Interface Design](ui-design.md)
- [Software Architecture](architecture.md)
- [REST API Design](api-design.md)
- [Business Rules](../planning/business-rules.md)

### References

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/)
- [CSS Custom Properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Using_CSS_custom_properties)
- [Lucide Icons](https://lucide.dev/)
- [Inter Typeface](https://rsms.me/inter/)
- [Figma](https://www.figma.com/)

## 17. Document Status

This document establishes the initial
visual and component design foundations
of UniTrack.

The specification includes:

- Initial visual identity.
- Color and typography systems.
- Spacing and geometry conventions.
- Responsive layout foundations.
- Thirty-four component responsibilities.
- Iconography and feedback conventions.
- Academic visualization policies.
- Accessibility foundations.
- CSS reference design tokens.
- Thirteen design decisions.

Screen-specific layouts and the initial editable Figma reference library have been completed and visually approved by the project owner. React implementation and runtime accessibility verification remain pending.

**Design foundations and visual reference library:** Complete for Phase 0.

**Component implementation:** Not started.

**Accessibility verification:** Pending.

**Project phase:** Phase 0 - Planning and Design.
