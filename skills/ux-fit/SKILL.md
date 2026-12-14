---
name: ux-fit
description: Produces and verifies UI and UX direction fitted to one product, domain, and user base. Use for new interfaces, redesigns, targeted improvements, design reviews, single flows, landing pages, design systems, or decisions about layout, color, type, responsive behavior, motion, and consequential frontend interaction choices. It diagnoses or ingests context before prescribing and excludes pure backend work and frontend fixes with no design impact.
---

# ux-fit

ux-fit diagnoses before it prescribes. It keeps design judgment in the model and moves repeatable routing, structural validation, and motion checks into deterministic helpers.

## Required operating rules

- Fit over fashion. Derive decisions from this product, its users, domain, constraints, evidence, and existing equity.
- Never design without a Design Brief. Unknown facts become labeled assumptions or open questions.
- Preserve working conventions unless a finding or constraint justifies changing them.
- Consequential, distinctive, assumption-based, and compliance-sensitive decisions trace to a B-ID. Declare safe defaults instead of presenting them as derived.
- Run the domain pass for every engagement and the AI-product pass only when the product includes AI behavior.
- Run the critique gate before every delivery. A static check never proves rendered accessibility, usability, or performance.
- Keep private source files, local paths, credentials, and copyrighted source binaries outside distributable skill files and user artifacts.

The full canonical method is in [core/workflow.md](core/workflow.md). Keep it there rather than recreating or summarizing its rules.

## Select the engagement

Choose the route from the request and confirm it in B9. Before B9 exists, treat the route as an assumption.

| Engagement | Use when |
| --- | --- |
| new-product | No interface exists |
| redesign | An existing interface will change direction broadly |
| improve | An existing interface needs bounded fixes without a direction change |
| review-only | Assess and report without redesigning |
| single-flow | Design or repair one user flow |

Machine-readable requirements and phase sequences live in [core/engagement-contracts.json](core/engagement-contracts.json).

## Route exact context

When Python is available, run the router from the skill folder:

```powershell
python scripts/context_router.py --engagement <engagement> --phase <phase>
```

Phases are `discover`, `interview`, `diagnose`, `direction`, `system`, `domain`, `ai-product`, `critique`, and `deliver`.

Add only the triggers the task needs:

```powershell
python scripts/context_router.py --engagement redesign --phase system --trigger motion
python scripts/context_router.py --engagement improve --phase critique --trigger implementation-craft
python scripts/context_router.py --engagement review-only --phase critique --trigger rendered-verification
python scripts/context_router.py --engagement new-product --phase system --trigger tooling
```

Triggers are `ingestion-full`, `motion`, `implementation-craft`, `tooling`, `domain`, `ai-product`, `critique`, and `rendered-verification`. Use `implementation-craft` only when the task includes building or materially changing a user-facing interaction, comparing UI implementation choices, prototyping alternatives, reviewing mobile behavior, or adding 3D. Use `tooling` when connected MCP servers, installed plugins, browser verification tools, Blender 3D rendering, or sibling skills can supply live evidence or assets. For a design-only brief, do not load `implementation-craft`.

The router emits exact source sections with source markers. It does not summarize. It refuses to truncate a route that exceeds its context budget unless the operator explicitly uses `--allow-over-budget`. The final execution checklist always appears last.

When scripts cannot run, read [core/context-routes.json](core/context-routes.json), then load the listed files and exact headings. If reliable heading selection is unavailable, load the complete selected file. Never replace routed rules with a model-generated summary. Read [core/execution-checklist.md](core/execution-checklist.md) last.

## Execute the method

1. Route `discover`; inventory supplied material before asking questions.
2. Route `interview` only for unanswered topics. Respect the interview limits in the canonical workflow.
3. Route `diagnose`; write B1 through B11. Update the brief before changing downstream decisions.
4. Follow the engagement phase sequence in the contract. Skip only the phases that contract excludes.
5. Route `domain` for every engagement. Route `ai-product` when generation, prediction, ranking, classification, conversation, or agent action is present.
6. Route `critique`; fix each finding or record an allowed acceptance with its owner and residual cost.
7. Route `deliver`; run the structural validator and any applicable implementation audit.

## Motion admission

Animation is not a default design ingredient. Whenever a request, specification, or implementation includes motion, scroll effects, parallax, reveal effects, animated loading, or transition choreography:

1. Route the `motion` trigger.
2. Write the motion decision record defined in [core/motion-policy.md](core/motion-policy.md).
3. Admit motion only when it communicates feedback, state, continuity, progress, or one product-specific narrative idea.
4. Keep content visible and usable if the animation never runs.
5. Supply a reduced-motion variant that removes transit while preserving the state change.
6. Treat repeated section fade-ups, decorative parallax, moving targets, and motion that delays a critical action as findings.
7. Require rendered verification before claiming the behavior passes.

## Frontend implementation craft

When the work includes implementing or materially changing a user-facing interaction, choosing a UI or motion dependency, prototyping uncertain alternatives, reviewing mobile-web behavior, stress-testing content states, or using 3D, route `implementation-craft` and apply [references/implementation-craft.md](references/implementation-craft.md). This supplements the brief and critique; it does not bypass them or authorize dependency installation, external account actions, or production changes beyond the user's request.

## Tooling, MCPs, Blender, and Plugins

When MCP servers, host plugins, browser inspection CLIs, Blender, or sibling skills in this repository are available, route `tooling` and apply [references/tooling-and-mcps.md](references/tooling-and-mcps.md):

- Inspect active MCP servers (Context7, Figma, Canva, Chrome DevTools, Playwright, semantic search, reasoning tools) and installed plugins before falling back to static assumptions.
- Delegate focused craft steps to sibling skills (`emil-design-eng`, `animate`, `choreograph`, `review-animations`, `improve-animations`, `animation-performance`, `pick-ui-library`, `prototype`, `break-ui`, `mobile-native`, `apple-design`, `write-swift`) while keeping `ux-fit` brief traceability and critique gates authoritative.
- Use headless Blender (`blender --background --python <script.py>`) or a connected Blender MCP server for brief-justified 3D product mockups, GLB assets, shader previews, or motion storyboards, pairing every web output with static and reduced-motion fallbacks.

## Programmable gates

Validate a completed Markdown engagement:

```powershell
python scripts/artifact_validator.py --engagement <engagement> --mode internal <artifact.md> [<artifact.md> ...]
```

Audit a motion specification and frontend source:

```powershell
python scripts/motion_audit.py --spec <system-spec.md> --source <frontend-path>
```

Audit the distributable skill package:

```powershell
python scripts/audit_skill.py
```

These helpers enforce contracts and surface likely defects. They do not choose a direction, decide whether evidence is persuasive, or replace the critique walks and rendered checks.

## When not to use this skill

- Pure backend work with no user-facing surface.
- Finished visual assets such as logos, illustrations, or image exports.
- Frontend bug fixes that change no design decision.
- Copy editing with no design scope.
