# Frontend implementation craft

Load this reference only when the task includes user-facing implementation, UI or motion dependency selection, meaningful design prototyping, mobile-web review, adversarial content-state checks, or a 3D interface. The Design Brief and motion policy remain authoritative; this file adds implementation decisions without prescribing a visual style.

## Choose the smallest fitting implementation

- Inspect the current framework, component system, styles, dependencies, and project conventions before proposing a tool. Prefer an existing, maintained project dependency when it meets the interaction and accessibility needs; do not add a package for a simple effect that the platform already handles.
- Select by required behavior, not popularity: component primitives for keyboard/focus/dismissal semantics; animation tools only when the interaction needs orchestration, layout continuity, gestures, or interruption that native CSS/Web APIs do not adequately provide. Verify current official documentation and compatibility when APIs or versions matter.
- Treat curated libraries and pattern sites as candidate sources, not authorities. Check maintenance, framework/version fit, bundle and runtime cost, accessibility behavior, license, and migration burden. Adapt examples to the project's tokens and states; do not copy snippets blindly or replace working dependencies without a user-relevant reason.
- Never install a dependency, run a remote installer, or authorize an external agent/service merely because a reference recommends it. Installation or external mutation must be within the user's request.

## Prototype only when it resolves a real decision

Use an isolated, disposable prototype when the brief leaves a consequential design choice open and materially different alternatives are cheaper to compare than to debate. Keep it outside production paths, reuse the product's real tokens and representative content, label the alternatives by the decision they test, and compare their trade-offs against B-IDs. Do not make multiple variants a ritual. Integrate a chosen option only after the user selects it or the request clearly authorizes the choice; remove temporary scaffolding only when its location and ownership are clear.

## Complete the interaction, not just its happy path

For each changed component, inspect only the states its behavior requires: resting, focus-visible, keyboard activation, pointer/touch activation, disabled, loading, empty, error, success, and dismissal or cancellation. Stress the layout with representative extremes that could change the design decision: long/localized labels, unusually large or empty data, slow or failed content, zoom/text scaling, narrow viewports, and keyboard/touch input. Record the tested cases and unresolved cases; a source-code scan is not proof of rendered behavior.

For mobile web, check input-capability behavior (not user-agent guesses), viewport and safe-area handling, touch targets, scroll/gesture conflicts, virtual keyboard overlap, and sticky hover states. Test on a real device when these platform behaviors are material; otherwise state that emulation or source inspection leaves them unverified. Preserve user zoom and keyboard access.

## Motion implementation and external pattern sources

Motion still needs the purpose, B-ID trace, reduced-motion variant, and rendered verification required by `core/motion-policy.md`. Choose the implementation by behavior and existing stack: CSS for straightforward state transitions; the Web Animations API when script control is needed for a DOM animation; an established project animation library when layout, exit, orchestration, or gesture behavior justifies it. Avoid `transition: all`; specify properties, and profile the rendered result rather than assuming a property or library is always cheap. Consult current platform/library documentation for performance behavior.

[Transitions.dev](https://transitions.dev/) may be consulted as an optional catalog of motion patterns or implementation aid. It is not a required dependency, design system, or substitute for ux-fit's admission and accessibility checks. Verify current feature availability, terms, and project compatibility before adopting or installing anything; adapt only patterns that serve the product and its existing motion tokens.

## When to use Three.js

Choose [Three.js](https://threejs.org/docs/) only when spatial interaction, manipulable 3D data, or a product-specific 3D explanation adds information or control that a static asset, CSS, SVG, or 2D canvas cannot deliver adequately. Do not add a continuously rendered scene as generic decoration. Before implementation, check the target devices, graphics capability, asset weight, loading cost, input model, and a usable non-WebGL or reduced-motion fallback.

Keep essential instructions, controls, labels, and outcomes in accessible DOM content; provide a concise equivalent description or alternative for canvas-only content. Make interaction keyboard-operable where applicable, avoid camera motion that users cannot stop, and respect reduced motion. Follow the installed Three.js version's official guidance for renderer choice, resource disposal, and scene memory and draw-call budgets; measure on target hardware and release GPU resources when no longer used. The canvas is not a replacement for an accessible interface.

When a brief calls for pre-rendered 3D product mockups, lighting studies, GLTF/GLB assets, or storyboard renders rather than real-time WebGL alone, coordinate Blender CLI or a connected Blender MCP server alongside available MCP servers and sibling skills as specified in [references/tooling-and-mcps.md](tooling-and-mcps.md).

## Verify and report honestly

Use the existing rendered-verification route for visual, responsive, accessibility, and interaction checks. For motion or 3D, verify on the target device class and input mode when practical; inspect frame behavior under representative load and verify the fallback. Report what was actually exercised and what remains unverified. `motion_audit.py` and structural tests can find likely source defects; they cannot certify rendered quality, assistive-technology behavior, or frame rate.

## Source lineage

This reference is an original, selective adaptation, distinct from a copy of upstream skill text, of implementation themes in [emilkowalski/skills](https://github.com/emilkowalski/skills), source snapshot `2d228630ba1446365f614a108cb8252f1feda202` ([MIT license](https://github.com/emilkowalski/skills/blob/main/LICENSE)). Relevant upstream modules include `emil-design-eng`, `animate`, `animation-performance`, `pick-ui-library`, `prototype`, `mobile-native`, and `break-ui`. ux-fit's own brief, traceability, accessibility, and critique rules take precedence where the approaches differ.
