# UniTrack — Wireframe Inventory

Version: 1.0 | Phase 0 — Planning and Design | Day 6

[Editable Figma source](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design) · [UI specification](../design/ui-design.md) · [Design system](../design/design-system.md)

The project owner visually reviewed the wireframes and approved the icon and scrolling refinements. All examples contain synthetic academic data. SVG snapshots were exported from the existing Figma frames; they are static, retain text, and do not implement navigation, scrolling, validation or API calls. Font rendering depends on available fonts. The editable Figma file remains the design source of truth.

## Screen inventory

| ID | Screen | Desktop SVG | Mobile SVG | Figma desktop | Figma mobile |
|---|---|---|---|---|---|
| UI-001 | Landing Page | [SVG](desktop/ui-001.svg) | [SVG](mobile/ui-001.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=13-2) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=14-2) |
| UI-002 | Login Page | [SVG](desktop/ui-002.svg) | [SVG](mobile/ui-002.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=13-40) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=14-23) |
| UI-003 | Registration Page | [SVG](desktop/ui-003.svg) | [SVG](mobile/ui-003.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=13-59) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=14-43) |
| UI-004 | Academic Dashboard | [SVG](desktop/ui-004.svg) | [SVG](mobile/ui-004.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=13-88) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=14-72) |
| UI-005 | Academic Periods | [SVG](desktop/ui-005.svg) | [SVG](mobile/ui-005.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=13-157) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=14-97) |
| UI-006 | Course Collection | [SVG](desktop/ui-006.svg) | [SVG](mobile/ui-006.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=13-213) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=14-121) |
| UI-007 | Course Details | [SVG](desktop/ui-007.svg) | [SVG](mobile/ui-007.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=13-271) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=14-154) |
| UI-008 | Academic Calendar | [SVG](desktop/ui-008.svg) | [SVG](mobile/ui-008.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=13-351) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=14-198) |
| UI-009 | User Profile | [SVG](desktop/ui-009.svg) | [SVG](mobile/ui-009.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=13-489) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=14-307) |
| UI-010 | Not Found Page | [SVG](desktop/ui-010.svg) | [SVG](mobile/ui-010.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=13-533) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=14-326) |

Desktop frames: 1440 × 1024. Mobile frames: 390 × 844, with a 64px topbar and 780px vertical scroll viewport. Static SVGs show the viewport, not necessarily all scrollable content.

## Dialog inventory

| ID | Dialog | SVG | Figma |
|---|---|---|---|
| DLG-001 | Create or edit period | [SVG](dialogs/dlg-001.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=15-165) |
| DLG-002 | Create or edit course | [SVG](dialogs/dlg-002.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=15-188) |
| DLG-003 | Configure grading parameters | [SVG](dialogs/dlg-003.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=15-216) |
| DLG-004 | Create or edit assessment | [SVG](dialogs/dlg-004.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=15-239) |
| DLG-005 | Manage assessment grade | [SVG](dialogs/dlg-005.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=15-272) |
| DLG-006 | Schedule assessment | [SVG](dialogs/dlg-006.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=15-287) |
| DLG-007 | Create or edit custom event | [SVG](dialogs/dlg-007.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=15-310) |
| DLG-008 | View calendar item | [SVG](dialogs/dlg-008.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=15-343) |
| DLG-009 | Confirm resource deletion | [SVG](dialogs/dlg-009.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=15-356) |
| DLG-010 | Discard unsaved changes | [SVG](dialogs/dlg-010.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=15-368) |

## Interface state inventory

| ID | State | SVG | Figma |
|---|---|---|---|
| UIS-001 | Initial loading | [SVG](states/uis-001.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-2) |
| UIS-002 | Refreshing | [SVG](states/uis-002.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-6) |
| UIS-003 | Empty collection | [SVG](states/uis-003.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-10) |
| UIS-004 | No active period | [SVG](states/uis-004.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-16) |
| UIS-005 | No graded assessments | [SVG](states/uis-005.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-22) |
| UIS-006 | Incomplete planning | [SVG](states/uis-006.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-26) |
| UIS-007 | Field validation error | [SVG](states/uis-007.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-30) |
| UIS-008 | Submission pending | [SVG](states/uis-008.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-34) |
| UIS-009 | Mutation success | [SVG](states/uis-009.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-38) |
| UIS-010 | Retrieval error | [SVG](states/uis-010.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-42) |
| UIS-011 | Invalid session | [SVG](states/uis-011.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-48) |
| UIS-012 | Unknown mutation outcome | [SVG](states/uis-012.svg) | [Frame](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-54) |

## Other editable artifacts

- [Cover](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-129)
- [Foundations](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=11-105) — 91 variables in five collections and seven text styles.
- [Components](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=1-3) — 27 original components/variants and 25 local Lucide SVG components.
- [First-time use](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-60), [academic management](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-82), [historical period](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-98), [calendar](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=16-111).
- [Prototype page](https://www.figma.com/design/wU7WkRQXZbT3h0VH9zTqit/UniTrack-%E2%80%94-UI-UX-Design?node-id=1-7) — optional full interactive prototype not built.

## Maintenance

Update the editable design first, then regenerate affected SVGs and review this inventory and the UI specification. Keep stable UI/DLG/UIS identifiers. Optional features remain governed by the approved requirements. SVGs contain Lucide icon artwork; see [Lucide license](https://github.com/lucide-icons/lucide/blob/main/LICENSE). Runtime accessibility and functionality require implementation and testing.
