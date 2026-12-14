# Tooling, MCPs, Blender, and Plugins

Load this reference when an engagement can benefit from connected MCP servers, installed plugins, browser inspection runtimes, Blender 3D rendering, or sibling skills in this repository. The Design Brief (B1 through B11), motion admission rules, and Critique Gate remain authoritative. Available tools supply live evidence, assets, and specialized craft execution without overriding brief decisions.

## 1. Detect available capabilities first

Inspect the tools, MCP servers, plugins, sibling skills, and local binaries active in the current host session before falling back to static code inspection or manual approximations.

- Use an available MCP server, plugin, or local CLI when it produces higher-precision evidence or output than manual prose.
- Confirm local binary availability on the host path before proposing a local render or browser step.
- Never install dependencies, run remote installers, or authenticate third-party accounts unless the user request authorizes that mutation.
- Record every tool actually executed alongside any capability gap that leaves a check unverified.

## 2. Coordinate sibling skills in this repository

When working inside this skill collection, keep `ux-fit` as the orchestrator for diagnosis, Design Brief traceability (B-IDs), domain checks, and critique closure. Delegate specialized craft sub-tasks to the focused sibling skills when relevant:

| Need | Sibling skill(s) | Coordination boundary |
| --- | --- | --- |
| Motion design and choreography | `animate`, `animate-expo`, `choreograph`, `animation-vocabulary` | Every admitted effect still requires a motion decision record and B-ID trace under `core/motion-policy.md`. |
| Motion audit and cleanup | `review-animations`, `improve-animations`, `find-animation-opportunities`, `remove-animations`, `animation-performance` | Run beside `scripts/motion_audit.py` and confirm reduced-motion behavior in a live browser. |
| Visual craft, Apple idioms, and Swift | `emil-design-eng`, `apple-design`, `write-swift` | Preserve existing product equity from B4 instead of replacing it with a generic visual skin. |
| Dependency choice and toast UX | `pick-ui-library`, `ask-sonner` | Verify maintenance, bundle impact, accessibility semantics, and project stack compatibility first. |
| Prototyping and stress-testing | `prototype`, `break-ui`, `mobile-native` | Compare only open brief decisions and verify worst-case states on rendered viewports. |

## 3. MCP servers and installed plugins

Select connected MCP servers and host plugins by the question each phase needs answered:

- **Framework and API documentation MCPs (such as Context7):** Retrieve current documentation for CSS features, component primitives, accessibility patterns, motion libraries, Three.js, or mobile SDKs before writing implementation specs or code.
- **Design-tool MCPs (such as Figma, Canva, or Mobbin when connected):** Read live frames, variables, typography scales, spacing tokens, and component hierarchies directly from source design files rather than guessing dimensions from descriptions.
- **Browser inspection and performance MCPs or CLIs (such as Chrome DevTools MCP, Playwright, gstack `/browse`, `web-perf`, or `design-review`):** Execute `core/rendered-verification.md` against the real rendered product. Measure computed text and focus contrast, traverse every interactive control by keyboard, emulate `prefers-reduced-motion: reduce`, capture multi-viewport screenshots, and measure Core Web Vitals (LCP, INP, CLS).
- **Visual comparison and artifact CLIs (such as `lavish-axi` or isolated HTML comparison boards):** Render interactive direction candidates, token palettes, and before-after UI comparisons when the user must pick between materially different options.
- **Structured reasoning and retrieval MCPs (such as `sequential-thinking`, semantic search tools, or read-only web search):** Decompose conflicting layout, domain, and accessibility constraints or verify current WCAG and WAI-ARIA specifications.

## 4. Blender and 3D asset workflows

Use Blender (via headless CLI `blender --background --python <script.py>` or a connected Blender MCP server) only when B-IDs justify 3D visual artifacts that 2D vector, CSS, or typography cannot deliver adequately.

Appropriate uses include product hardware mockups, isometric architectural or technical diagrams, custom shader or lighting studies, GLTF/GLB assets prepared for Three.js scenes, and storyboarded motion-ad renders. Never add decorative 3D scenes that compete with task legibility or inflate load times without brief justification.

When running a Blender workflow:

1. Anchor camera framing, lighting mood, surface materials, and background values to the approved Design Brief tokens, including separate dark and light theme treatments when the interface supports both.
2. Keep scenes reproducible in versioned Python scripts or clean `.blend` sources with explicit resolution, sample count, seed, and camera parameters.
3. Export web-ready deliverables within clear asset byte budgets (compressed WebP, AVIF, PNG with clean alpha, or Draco-compressed GLB) and pair any animated or interactive 3D surface with a static poster image, accessible DOM text equivalent, and reduced-motion fallback.
4. Keep heavy raw render frames, multi-gigabyte caches, and client-specific brand exports outside distributable skill repositories.

## 5. Evidence discipline

Report the exact tool, MCP server, browser engine, or Blender version used for each check or asset. Static code analysis, unit tests, and source audits report structural findings only. Mark accessibility, contrast, responsiveness, animation frame pacing, and visual quality as verified only after inspecting the rendered output.
