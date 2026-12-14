# Rendered verification

Use this contract when a built interface is available. Design-stage specifications may state expected behavior, but they remain specified, not verified, until these checks run against the rendered product.

## Test matrix

Build the matrix from B2 and B5. Include each supported device class, viewport failure point, input mode, theme, zoom or text scale, locale expansion case, network condition, and reduced-motion preference that can change the result.

## Required checks

- Complete the primary task and the worst-moment scenario with keyboard, pointer, and touch where each applies.
- Verify focus order, visible focus, and that sticky or overlaying content does not obscure the focused target.
- Measure rendered text, component, and focus contrast on every actual surface and state.
- Verify reflow, text spacing, long content, empty, loading, partial, error, overflow, and permission-denied states where applicable.
- Confirm that a failed request preserves entered data and offers a usable recovery route.
- Execute these checks through available browser inspection MCPs or CLIs (such as Chrome DevTools MCP, Playwright, or headless browse tools documented in [references/tooling-and-mcps.md](../references/tooling-and-mcps.md)) whenever a running build is reachable.
- Record the observable result, environment, and evidence. Do not convert a specification into a PASS.

## Motion checks

- Disable animation or prevent its script from running. All content and controls remain present and usable.
- Enable reduced motion. Transit, parallax, view scaling, and nonessential travel disappear while state changes remain perceivable.
- Scroll quickly, revisit the surface, navigate by keyboard, and use find-in-page. No content waits hidden behind a trigger.
- Interact while data updates. A target does not move under the pointer, finger, or focus indicator.
- Inspect layout stability and responsiveness during each effect on every supported device class.
- Confirm that automatic motion follows the pause, stop, flash, and duration constraints in references/foundations.md section 9 and references/critique.md Walk 5.4.
